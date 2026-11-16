#pragma once

#include <stdbool.h>
#include <stdio.h>

// Initial D 4 and 5 cards kept on ArcServer ([Cards] ARCSERVER and AIME_ACCESS_CODE). The game runs with its own file
// card (cFileCardIF, InidCrdNNN.crd); the card file lives in a folder of its own, filled from the server when the
// loader starts and sent back each time the game writes it. The access code only picks the player's card, as Initial
// D Zero's Aime does.

#ifdef __cplusplus
extern "C"
{
#endif

    // After initPatch (idCardSize known). Points ID_CARDFOLDER at the server card's folder when the server is set.
    void idCardServerInit(void);
    bool idCardServerActive(void);
    // sharedFopen's card branch: a card file opened for writing is sent to the server when it is closed
    void idCardServerOpened(FILE *file, const char *path, const char *mode);
    // sharedFclose, after the file is closed
    void idCardServerClosed(FILE *file);

#ifdef __cplusplus
}
#endif
