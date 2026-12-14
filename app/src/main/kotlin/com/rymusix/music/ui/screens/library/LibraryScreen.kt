/**
 * Rymusix Project (C) 2026
 * Metrolist Project (C) 2026
 * Licensed under GPL-3.0 | See NOTICE for contributors
 */

package com.rymusix.music.ui.screens.library

import androidx.compose.runtime.Composable
import com.rymusix.music.LocalNavController

@Composable
fun LibraryScreen() {
    val navController = LocalNavController.current
    RymusixLibraryHome(navController)
}
