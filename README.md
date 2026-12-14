<div align="center">

# Rymusix 🎧

**Rymusix** is an Android music player and YouTube Music client, maintained in the `riynkkazis/rym-usix` repository.

A personal continuation of the upstream Blazify project, rebranded and maintained under the Rymusix identity.

</div>

## Project

- **App name:** Rymusix
- **Android:** 8.0 (API 26) and newer
- **Technology:** Kotlin, Jetpack Compose, Media3 / ExoPlayer
- **Repository:** [riynkkazis/rym-usix](https://github.com/riynkkazis/rym-usix)
- **Maintainer identity:** [@riynkkazis](https://github.com/riynkkazis)

## Features

Rymusix retains the upstream application's core capabilities, including music streaming, local music playback, offline downloads, synced lyrics, playlists, equalizer, widgets, Android Auto, and theming.

## Build

The project uses the Gradle wrapper and requires JDK 21 plus Android SDK platform 37.

```bash
./gradlew assembleFossRelease
```

The Android application ID and namespace are **`com.rymusix.music`**. This replaces the upstream Blazify package ID. Android treats the new ID as a separate app: users moving from an installed `com.blazify.music` build must back up any local data, uninstall the old app, then install Rymusix. App data is not guaranteed to migrate automatically.

## Upstream, attribution, and license

Rymusix is derived from [rajendra7169/blazify](https://github.com/rajendra7169/blazify). The upstream project's contributors, notices, and third-party licenses remain acknowledged in this repository. This rebrand does not claim authorship of the upstream code.

This project is distributed under the **GNU General Public License v3.0**. See [LICENSE](LICENSE) and [NOTICE](NOTICE). If you distribute modified builds, preserve the license and required notices and provide the corresponding source under the GPL-3.0 terms.

## Project ownership

Repository and maintenance identity: **riynkkazis**.
