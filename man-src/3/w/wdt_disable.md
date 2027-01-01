---
title: "wdt_disable(3)"
name: "wdt_disable"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wdt_disable/"
description: "wdt.h"
---

<p>wdt.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define wdt_reset()
#define wdt_enable(timeout)
#define WDTO_15MS 0
#define WDTO_30MS 1
#define WDTO_60MS 2
#define WDTO_120MS 3
#define WDTO_250MS 4
#define WDTO_500MS 5
#define WDTO_1S 6
#define WDTO_2S 7
#define WDTO_4S 8
#define WDTO_8S 9</code></pre><h3>Functions</h3><pre><code>static void wdt_enable (const uint8_t value)
static void wdt_disable (void)</code></pre><h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
