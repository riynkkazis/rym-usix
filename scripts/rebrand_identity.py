#!/usr/bin/env python3
from __future__ import annotations
import re
from io import BytesIO
from pathlib import Path
import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SVG = ROOT / "branding" / "rymusix-mark.svg"
IDENTITY = {"developer_role","developer_role_short","developer_bio","about_developer_role","about_me_body","made_with_love","star_prompt_body","star_prompt_body_short"}
URLS = {
    "github_releases_url":"https://github.com/riynkkazis/rym-usix/releases",
    "rymusix_repo_url":"https://github.com/riynkkazis/rym-usix",
    "rymusix_repo_url":"https://github.com/riynkkazis/rym-usix",
    "developer_github_url":"https://github.com/riynkkazis",
    "developer_website_url":"https://github.com/riynkkazis",
}
DEFAULTS = {
    "developer_role":"Develops and maintains Rymusix",
    "developer_role_short":"Independent developer",
    "developer_bio":"Independent developer maintaining Rymusix, a community-derived Android music player. Original upstream contributors are credited in the project notices.",
    "about_developer_role":"Independent developer",
    "about_me_body":"I maintain Rymusix, an Android music player derived from the Rymusix project. I continue its development while preserving credit to the original contributors and open-source licenses.",
    "made_with_love":"Made with ❤️ by riyank azis",
    "star_prompt_body":"Rymusix is maintained independently and shared free of ads or tracking. A GitHub star helps more listeners discover it.",
    "star_prompt_body_short":"A GitHub star helps more listeners discover Rymusix.",
}
TRANSLATIONS = {
 "values-in":{
  "developer_role":"Mengembangkan dan memelihara Rymusix","developer_role_short":"Pengembang independen",
  "developer_bio":"Pengembang independen yang memelihara Rymusix, pemutar musik Android berbasis komunitas. Kontributor proyek asli tetap dicantumkan dalam pemberitahuan proyek.",
  "about_developer_role":"Pengembang independen","about_me_body":"Saya memelihara Rymusix, pemutar musik Android turunan dari proyek Rymusix. Saya melanjutkan pengembangannya sambil tetap memberikan kredit kepada kontributor asli dan mempertahankan lisensi sumber terbuka.",
  "made_with_love":"Dibuat dengan ❤️ oleh riyank azis","star_prompt_body":"Rymusix dikelola secara independen dan dibagikan gratis tanpa iklan atau pelacakan. Bintang GitHub membantu lebih banyak pendengar menemukannya.",
  "star_prompt_body_short":"Bintang GitHub membantu lebih banyak orang menemukan Rymusix."},
 "values-es":{
  "developer_role":"Desarrolla y mantiene Rymusix","developer_role_short":"Desarrollador independiente",
  "developer_bio":"Desarrollador independiente que mantiene Rymusix, un reproductor de música para Android derivado de la comunidad. Los colaboradores originales aparecen acreditados en los avisos del proyecto.",
  "about_developer_role":"Desarrollador independiente","about_me_body":"Mantengo Rymusix, un reproductor de música para Android derivado del proyecto Rymusix. Continúo su desarrollo y conservo el reconocimiento a los colaboradores originales y las licencias de código abierto.",
  "made_with_love":"Hecho con ❤️ por riyank azis","star_prompt_body":"Rymusix se mantiene de forma independiente y se ofrece gratis, sin anuncios ni seguimiento. Una estrella en GitHub ayuda a que más personas lo descubran.",
  "star_prompt_body_short":"Una estrella en GitHub ayuda a más personas a descubrir Rymusix."},
 "values-ja":{
  "developer_role":"Rymusixの開発と保守","developer_role_short":"個人開発者",
  "developer_bio":"コミュニティ由来のAndroid音楽プレーヤー、Rymusixを保守する独立開発者です。元のプロジェクトの貢献者はプロジェクトの告知に記載しています。",
  "about_developer_role":"個人開発者","about_me_body":"Rymusixプロジェクトから派生したAndroid音楽プレーヤー、Rymusixを保守しています。元の貢献者への謝辞とオープンソースライセンスを尊重しながら開発を続けています。",
  "made_with_love":"❤️ riyank azis が開発","star_prompt_body":"Rymusixは独立して保守され、広告やトラッキングなしで無料公開されています。GitHubのスターは、より多くの人にこのアプリを知ってもらう助けになります。",
  "star_prompt_body_short":"GitHubのスターでRymusixを広めることができます。"},
 "values-fr":{
  "developer_role":"Développe et maintient Rymusix","developer_role_short":"Développeur indépendant",
  "developer_bio":"Développeur indépendant qui maintient Rymusix, un lecteur de musique Android issu d’un projet communautaire. Les contributeurs d’origine sont crédités dans les mentions du projet.",
  "about_developer_role":"Développeur indépendant","about_me_body":"Je maintiens Rymusix, un lecteur de musique Android dérivé du projet Rymusix. Je poursuis son développement tout en préservant le crédit aux contributeurs d’origine et le respect des licences libres.",
  "made_with_love":"Fait avec ❤️ par riyank azis","star_prompt_body":"Rymusix est maintenu de manière indépendante et proposé gratuitement, sans publicité ni suivi. Une étoile sur GitHub aide d’autres personnes à le découvrir.",
  "star_prompt_body_short":"Une étoile sur GitHub aide d’autres personnes à découvrir Rymusix."},
 "values-de":{
  "developer_role":"Entwickelt und pflegt Rymusix","developer_role_short":"Unabhängiger Entwickler",
  "developer_bio":"Unabhängiger Entwickler, der Rymusix pflegt, einen gemeinschaftlich entstandenen Android-Musikplayer. Die ursprünglichen Mitwirkenden sind in den Projekthinweisen aufgeführt.",
  "about_developer_role":"Unabhängiger Entwickler","about_me_body":"Ich pflege Rymusix, einen Android-Musikplayer, der aus dem Rymusix-Projekt hervorgegangen ist. Ich setze die Entwicklung fort und würdige dabei die ursprünglichen Mitwirkenden sowie die Open-Source-Lizenzen.",
  "made_with_love":"Mit ❤️ von riyank azis erstellt","star_prompt_body":"Rymusix wird unabhängig gepflegt und kostenlos ohne Werbung oder Tracking bereitgestellt. Ein GitHub-Stern hilft anderen, die App zu entdecken.",
  "star_prompt_body_short":"Ein GitHub-Stern hilft anderen, Rymusix zu entdecken."},
 "values-zh-rCN":{
  "developer_role":"开发并维护 Rymusix","developer_role_short":"独立开发者",
  "developer_bio":"负责维护 Rymusix 的独立开发者。这是一款社区衍生的 Android 音乐播放器，原项目贡献者已在项目声明中注明。",
  "about_developer_role":"独立开发者","about_me_body":"我负责维护 Rymusix。这是一款衍生自 Rymusix 项目的 Android 音乐播放器。我会在继续开发的同时保留对原始贡献者和开源许可证的致谢。",
  "made_with_love":"由 riyank azis 用 ❤️ 制作","star_prompt_body":"Rymusix 由独立开发者维护，免费提供且没有广告或跟踪。给 GitHub 项目点亮星标，可以帮助更多人发现它。",
  "star_prompt_body_short":"GitHub 星标可以帮助更多人发现 Rymusix."},
 "values-pt-rBR":{
  "developer_role":"Desenvolve e mantém o Rymusix","developer_role_short":"Desenvolvedor independente",
  "developer_bio":"Desenvolvedor independente que mantém o Rymusix, um reprodutor de música para Android derivado da comunidade. Os colaboradores originais são creditados nos avisos do projeto.",
  "about_developer_role":"Desenvolvedor independente","about_me_body":"Mantenho o Rymusix, um reprodutor de música para Android derivado do projeto Rymusix. Continuo seu desenvolvimento preservando os créditos aos colaboradores originais e as licenças de código aberto.",
  "made_with_love":"Feito com ❤️ por riyank azis","star_prompt_body":"O Rymusix é mantido de forma independente e distribuído gratuitamente, sem anúncios ou rastreamento. Uma estrela no GitHub ajuda mais pessoas a descobri-lo.",
  "star_prompt_body_short":"Uma estrela no GitHub ajuda mais pessoas a descobrir o Rymusix."},
 "values-ru":{
  "developer_role":"Разрабатывает и поддерживает Rymusix","developer_role_short":"Независимый разработчик",
  "developer_bio":"Независимый разработчик, поддерживающий Rymusix — музыкальный проигрыватель для Android, созданный на основе сообщества. Авторы исходного проекта указаны в уведомлениях проекта.",
  "about_developer_role":"Независимый разработчик","about_me_body":"Я поддерживаю Rymusix — музыкальный проигрыватель для Android, созданный на основе проекта Rymusix. Я продолжаю его развитие, сохраняя благодарность первоначальным участникам и соблюдая лицензии с открытым исходным кодом.",
  "made_with_love":"С ❤️ от riyank azis","star_prompt_body":"Rymusix поддерживается независимо и распространяется бесплатно, без рекламы и отслеживания. Звезда на GitHub поможет большему числу людей узнать о проекте.",
  "star_prompt_body_short":"Звезда на GitHub поможет большему числу людей узнать о Rymusix."},
 "values-vi":{
  "developer_role":"Phát triển và duy trì Rymusix","developer_role_short":"Nhà phát triển độc lập",
  "developer_bio":"Nhà phát triển độc lập duy trì Rymusix, trình phát nhạc Android có nguồn gốc từ cộng đồng. Những người đóng góp cho dự án gốc được ghi nhận trong thông báo của dự án.",
  "about_developer_role":"Nhà phát triển độc lập","about_me_body":"Tôi duy trì Rymusix, trình phát nhạc Android được phát triển từ dự án Rymusix. Tôi tiếp tục phát triển ứng dụng đồng thời giữ nguyên ghi nhận dành cho những người đóng góp ban đầu và giấy phép nguồn mở.",
  "made_with_love":"Được làm bằng ❤️ bởi riyank azis","star_prompt_body":"Rymusix được duy trì độc lập và cung cấp miễn phí, không quảng cáo hoặc theo dõi. Một lượt gắn sao trên GitHub giúp nhiều người biết đến ứng dụng hơn.",
  "star_prompt_body_short":"Một lượt gắn sao trên GitHub giúp nhiều người khám phá Rymusix."},
 "values-ko":{
  "developer_role":"Rymusix 개발 및 유지 관리","developer_role_short":"독립 개발자",
  "developer_bio":"커뮤니티 기반 Android 음악 플레이어 Rymusix를 유지 관리하는 독립 개발자입니다. 원 프로젝트 기여자는 프로젝트 고지에 명시되어 있습니다.",
  "about_developer_role":"독립 개발자","about_me_body":"Rymusix 프로젝트에서 파생된 Android 음악 플레이어 Rymusix를 유지 관리합니다. 원래 기여자에 대한 크레딧과 오픈 소스 라이선스를 지키면서 개발을 이어갑니다.",
  "made_with_love":"❤️로 만든 사람: riyank azis","star_prompt_body":"Rymusix는 독립적으로 유지 관리되며 광고나 추적 없이 무료로 제공됩니다. GitHub 별표는 더 많은 사람이 앱을 발견하는 데 도움이 됩니다.",
  "star_prompt_body_short":"GitHub 별표를 통해 더 많은 사람이 Rymusix를 발견할 수 있습니다."}
}
LINE = re.compile(r'(?P<prefix><string\s+name="(?P<key>[^"]+)"[^>]*>)(?P<value>.*?)(?P<suffix></string>)')

def normalize_xml(path: Path) -> bool:
    locale = path.parent.name
    default = locale == "values"
    translated = TRANSLATIONS.get(locale)
    original = path.read_text(encoding="utf-8")
    output = []
    for line in original.splitlines(keepends=True):
        m = LINE.search(line)
        if not m:
            output.append(line)
            continue
        old_key = m.group("key")
        key = old_key.lower()
        value = m.group("value")
        if key in {"coffee_dialog_subtitle", "buy_me_a_coffee"} or key.startswith("discord"):
            output.append(line)
            continue
        if not default and key in IDENTITY:
            if translated is None:
                continue
            value = translated[key]
        elif default and key in DEFAULTS:
            value = DEFAULTS[key]
        if key in URLS:
            value = URLS[key]
        elif key == "app_name" and default:
            value = "Rymusix"
        elif key != "about_me_body":
            value = value.replace("RYMUSIX", "RYMUSIX").replace("Rymusix", "Rymusix").replace("rymusix", "rymusix")
        prefix = m.group("prefix")
        if old_key != key:
            prefix = re.sub(r'name="[^"]+"', f'name="{key}"', prefix, count=1)
        output.append(line[:m.start()] + prefix + value + m.group("suffix") + line[m.end():])
    new = "".join(output)
    if new != original:
        path.write_text(new, encoding="utf-8")
        return True
    return False

def fit(source: Image.Image, size: int, fraction: float) -> Image.Image:
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    scale = min(size * fraction / source.width, size * fraction / source.height)
    w, h = max(1, round(source.width * scale)), max(1, round(source.height * scale))
    mark = source.resize((w, h), Image.Resampling.LANCZOS)
    canvas.alpha_composite(mark, ((size - w) // 2, (size - h) // 2))
    return canvas

def app_icon(source: Image.Image, size: int) -> Image.Image:
    palette = [(7, 9, 35), (12, 17, 62), (29, 24, 95), (9, 10, 42)]
    im = Image.new("RGBA", (size, size), (7, 9, 35, 255))
    pixels = im.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / max(1, 2 * (size - 1)) * (len(palette) - 1)
            n = min(len(palette) - 2, int(t))
            f = t - n
            a, b = palette[n], palette[n + 1]
            pixels[x, y] = tuple(round(a[k] * (1 - f) + b[k] * f) for k in range(3)) + (255,)
    im.alpha_composite(fit(source, size, 0.72))
    return im

def make_assets() -> int:
    png = cairosvg.svg2png(url=str(SVG), output_width=1024, output_height=1024)
    src = Image.open(BytesIO(png)).convert("RGBA")
    box = src.getchannel("A").getbbox()
    if not box:
        raise RuntimeError("No visible paths in Rymusix logo SVG.")
    src = src.crop(box)
    color = fit(src, 1024, 0.86)
    white = Image.new("RGBA", color.size, (255, 255, 255, 0))
    white.putalpha(color.getchannel("A"))
    black = Image.new("RGBA", color.size, (0, 0, 0, 0))
    black.putalpha(color.getchannel("A"))
    res = ROOT / "app/src/main/res"
    nd = res / "drawable-nodpi"
    nd.mkdir(parents=True, exist_ok=True)
    for name, im in [
        ("rymusix_logo.png", color), ("rymusix_logo_white.png", white),
        ("rymusix_logo_headphones.png", color), ("rymusix_logo_headphones_white.png", white),
        ("rymusix_logo_mono.png", black)
    ]:
        im.save(nd / name, "PNG", optimize=True)
    densities = {"mdpi": (108, 48), "hdpi": (162, 72), "xhdpi": (216, 96), "xxhdpi": (324, 144), "xxxhdpi": (432, 192)}
    for density, (fgsize, iconsize) in densities.items():
        folder = res / ("mipmap-" + density)
        folder.mkdir(parents=True, exist_ok=True)
        fit(src, fgsize, 0.86).save(folder / "ic_launcher_fg_rymusix.png", "PNG", optimize=True)
        icon = app_icon(src, iconsize)
        icon.save(folder / "ic_launcher.webp", "WEBP", quality=96, method=6)
        icon.save(folder / "ic_launcher_round.webp", "WEBP", quality=96, method=6)
        icon.save(folder / "ic_launcher_static.png", "PNG", optimize=True)
    icon1024 = app_icon(src, 1024)
    icon512 = icon1024.resize((512, 512), Image.Resampling.LANCZOS)
    for legacy in (nd / "blaze_logo.png", nd / "blaze_logo_white.png", nd / "blaze_logo_headphones.png", nd / "blaze_logo_headphones_white.png"):
        if legacy.exists():
            legacy.unlink()
    for folder in (res / "mipmap-mdpi", res / "mipmap-hdpi", res / "mipmap-xhdpi", res / "mipmap-xxhdpi", res / "mipmap-xxxhdpi"):
        legacy = folder / "ic_launcher_fg_blaze.png"
        if legacy.exists():
            legacy.unlink()
    icon512.save(ROOT / "app/src/main/ic_launcher-playstore.png", "PNG", optimize=True)
    fastlane = ROOT / "fastlane/metadata/android/en-US/images"
    fastlane.mkdir(parents=True, exist_ok=True)
    icon512.save(fastlane / "icon.png", "PNG", optimize=True)
    docs = ROOT / "docs/assets"
    docs.mkdir(parents=True, exist_ok=True)
    icon512.save(docs / "logo-512.png", "PNG", optimize=True)
    icon512.save(docs / "logo-512.webp", "WEBP", quality=96, method=6)
    icon1024.save(docs / "logo.png", "PNG", optimize=True)
    icon512.save(docs / "logo.webp", "WEBP", quality=96, method=6)
    color.resize((512, 512), Image.Resampling.LANCZOS).save(docs / "logo-tight.png", "PNG", optimize=True)
    icon1024.resize((64, 64), Image.Resampling.LANCZOS).save(docs / "favicon-64.png", "PNG", optimize=True)
    icon1024.resize((180, 180), Image.Resampling.LANCZOS).save(docs / "apple-touch-icon.png", "PNG", optimize=True)
    return 5 + len(densities) * 4 + 9

def update_xml() -> int:
    files = {
      ROOT / "app/src/main/res/drawable/app_logo.xml": '<?xml version="1.0" encoding="utf-8"?>\n<bitmap xmlns:android="http://schemas.android.com/apk/res/android" android:src="@drawable/rymusix_logo" android:gravity="center" />\n',
      ROOT / "app/src/main/res/drawable/splash_icon_animated.xml": '<?xml version="1.0" encoding="utf-8"?>\n<bitmap xmlns:android="http://schemas.android.com/apk/res/android" android:src="@drawable/rymusix_logo" android:gravity="center" />\n',
      ROOT / "app/src/main/res/drawable/ic_launcher_static_foreground.xml": '<?xml version="1.0" encoding="utf-8"?>\n<bitmap xmlns:android="http://schemas.android.com/apk/res/android" android:src="@drawable/rymusix_logo" android:gravity="center" />\n',
      ROOT / "app/src/main/res/drawable/ic_launcher_monochrome.xml": '<?xml version="1.0" encoding="utf-8"?>\n<bitmap xmlns:android="http://schemas.android.com/apk/res/android" android:src="@drawable/rymusix_logo_mono" android:gravity="center" />\n',
      ROOT / "app/src/main/res/values/ic_launcher_background.xml": '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">#080B2C</color>\n</resources>\n',
    }
    count = 0
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")
            count += 1
    for path in [
        ROOT / "app/src/main/res/drawable/ic_launcher_foreground_inset.xml",
        ROOT / "app/src/main/res/drawable/splash_background.xml",
    ]:
        if path.exists():
            old = path.read_text(encoding="utf-8")
            new = old.replace("Rymusix", "Rymusix")
            if new != old:
                path.write_text(new, encoding="utf-8")
                count += 1
    return count

def update_gradle() -> bool:
    path = ROOT / "app/build.gradle.kts"
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines()
    assignments = {
        "val applicationIdOverride =": 'val applicationIdOverride = (System.getenv("RYMUSIX_APPLICATION_ID") ?: System.getenv("RYMUSIX_APPLICATION_ID"))?.takeIf { it.isNotBlank() }',
        "val appNameOverride =": 'val appNameOverride = (System.getenv("RYMUSIX_APP_NAME") ?: System.getenv("RYMUSIX_APP_NAME"))?.takeIf { it.isNotBlank() }',
        "val debugKeystorePathOverride =": 'val debugKeystorePathOverride = (System.getenv("RYMUSIX_DEBUG_KEYSTORE_PATH") ?: System.getenv("RYMUSIX_DEBUG_KEYSTORE_PATH"))?.takeIf { it.isNotBlank() }',
        "val debugKeystorePassword =": 'val debugKeystorePassword = (System.getenv("RYMUSIX_DEBUG_KEYSTORE_PASSWORD") ?: System.getenv("RYMUSIX_DEBUG_KEYSTORE_PASSWORD"))?.takeIf { it.isNotBlank() } ?: "android"',
        "val debugKeyAlias =": 'val debugKeyAlias = (System.getenv("RYMUSIX_DEBUG_KEY_ALIAS") ?: System.getenv("RYMUSIX_DEBUG_KEY_ALIAS"))?.takeIf { it.isNotBlank() } ?: "androiddebugkey"',
        "val debugKeyPassword =": 'val debugKeyPassword = (System.getenv("RYMUSIX_DEBUG_KEY_PASSWORD") ?: System.getenv("RYMUSIX_DEBUG_KEY_PASSWORD"))?.takeIf { it.isNotBlank() } ?: "android"',
    }
    updated_lines = []
    for line in lines:
        stripped = line.lstrip()
        indent = line[:len(line) - len(stripped)]
        replacement_line = next((v for k, v in assignments.items() if stripped.startswith(k)), None)
        if replacement_line is not None:
            line = indent + replacement_line
        if line.strip() == "compileSdk = 37":
            line = line.replace("compileSdk = 37", "compileSdk = 36")
        updated_lines.append(line)
    updated = "\n".join(updated_lines) + ("\n" if original.endswith("\n") else "")
    updated = updated.replace('val baseApplicationId = "com.rymusix.music"', 'val baseApplicationId = "com.rymusix.music"')
    anchor = 'val baseApplicationId = "com.rymusix.music"'
    note = "// Stable package identity retained so existing installs can update in place.\n" + anchor
    if note not in updated:
        updated = updated.replace(anchor, note, 1)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        return True
    return False


def rename_legacy_paths_and_packages() -> tuple[int, int]:
    """Rename legacy project paths and package namespaces while retaining external IDs."""
    import os
    renamed = 0
    changed = 0

    def new_name(name: str) -> str:
        return (name.replace("BLAZIFY", "RYMUSIX")
                    .replace("Blazify", "Rymusix")
                    .replace("blazify", "rymusix")
                    .replace("BLAZE", "RYMUSIX")
                    .replace("Blaze", "Rymusix")
                    .replace("blaze", "rymusix"))

    # Rename directory entries top-down and update the walk list to traverse renamed paths.
    for current, dirs, files in os.walk(ROOT, topdown=True):
        current_path = Path(current)
        for index, dirname in enumerate(list(dirs)):
            old = current_path / dirname
            renamed_dir = new_name(dirname)
            new = current_path / renamed_dir
            if old != new and old.exists() and not new.exists():
                old.rename(new)
                dirs[index] = renamed_dir
                renamed += 1
        for filename in files:
            old = current_path / filename
            new = current_path / new_name(filename)
            if old != new and not new.exists():
                old.rename(new)
                renamed += 1

    text_ext = {".kt", ".kts", ".java", ".xml", ".json", ".properties", ".toml", ".yml", ".yaml", ".md", ".txt", ".gradle", ".proto", ".pro", ".sh", ".py", ".html", ".js", ".css"}
    excluded_names = {"LICENSE", "NOTICE", "README.md", "MIGRATION.md", "ROADMAP.md"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in text_ext or path.name in excluded_names:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if any(part in {"build", ".git"} for part in path.parts):
            continue
        try:
            original = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue

        updated = original.replace("com.blazify", "com.rymusix")
        if path.name == "build.gradle.kts" and path.parent.name == "app":
            updated = updated.replace('val baseApplicationId = "com.rymusix.music"', 'val baseApplicationId = "com.blazify.music"')

        normalized = path.as_posix().lower()
        is_discord_config = "/discord/" in normalized or path.name.lower() in {"discorddefaults.kt", "discordexternalassets.kt"}
        is_donation_qr = "coffee_qr" in normalized or "donation" in normalized
        is_build_identity_config = path.as_posix().endswith("app/build.gradle.kts")
        is_external_catalog = path.name == "libs.versions.toml"
        is_external_extractor = path.as_posix().endswith("innertube/build.gradle.kts")

        if not is_discord_config and not is_donation_qr and not is_build_identity_config and not is_external_catalog and not is_external_extractor:
            updated = (updated.replace("BLAZIFY", "RYMUSIX")
                              .replace("Blazify", "Rymusix")
                              .replace("blazify", "rymusix")
                              .replace("BLAZE", "RYMUSIX")
                              .replace("Blaze", "Rymusix")
                              .replace("blaze", "rymusix"))
        if is_external_catalog or is_external_extractor:
            updated = updated.replace("com.github.rajendra7169:RymusixExtractor", "com.github.rajendra7169:BlazifyExtractor")

        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    return renamed, changed


def main():
    renamed_paths, renamed_refs = rename_legacy_paths_and_packages()
    changed = 0
    for folder in (ROOT / "app/src/main/res").glob("values*"):
        if folder.is_dir():
            for path in folder.rglob("*.xml"):
                changed += int(normalize_xml(path))
    gradle = update_gradle()
    assets = make_assets()
    xml = update_xml()
    print(f"Legacy paths renamed: {renamed_paths}")
    print(f"Source/config files updated: {renamed_refs}")
    print(f"Resource XML files changed: {changed}")
    print(f"RYMUSIX_* environment aliases added (legacy RYMUSIX_* still accepted): {gradle}")
    print(f"Brand image assets generated: {assets}")
    print(f"Drawable/icon XML files updated: {xml}")
    print("Deferred untouched: donation QR strings/assets and Discord configuration.")
    print("Compatibility retained: applicationId com.rymusix.music and existing deep links; namespace migrated to com.rymusix.music.")

if __name__ == "__main__":
    main()
