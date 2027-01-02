---
title: "rgbds(7)"
name: "rgbds"
section: "7"
letter: "r"
url: "/docs/linux/man/7-rgbds/"
description: "rgbds – Rednex Game Boy Development System"
---

<p><code>rgbds</code> – Rednex Game Boy Development System</p> <h2>EXAMPLES</h2>
<p>To get a working ROM image from a single assembly source file:</p> <pre>$ rgbasm -o game.o game.asm
$ rgblink -o game.gb game.o
$ rgbfix -v -p 0 game.gb</pre> <p>Or in a single command line, without creating an intermediate object file:</p> <pre>$ (rgbasm -o - - | rgblink -o - - | rgbfix -v -p 0) &lt; game.asm &gt; game.gb</pre> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgbasm(5), rgblink(1), rgblink(5), rgbfix(1), rgbgfx(1), gbz80(7), rgbds(5)</p> <h2>HISTORY</h2>
<ul> <li>1996-10-01: Carsten Sørensen (a.k.a. SurfSmurf) releases xAsm, xLink, and RGBFix, a Game Boy SM83 (GBZ80) assembler/linker system for DOS/Win32.</li> <li>1997-07-03: Sørensen releases ASMotor, packaging the three programs together and moving towards making them a general-purpose target-independent system.</li> <li>1999-08-01: Justin Lloyd (a.k.a. Otaku no Zoku) adapts ASMotor to re-focus on SM83 assembly/machine code, and releases this version as RGBDS.</li> <li>2009-06-11: Vegard Nossum adapts the code to be more UNIX-like and releases this version as rgbds-linux.</li> <li>2010-01-12: Anthony J. Bentley forks Nossum's repository. The fork becomes the reference implementation of RGBDS.</li> <li>2010-09-25: Sørensen continues development of <a href="https://github.com/asmotor/asmotor">ASMotor</a> to this day.</li> <li>2015-01-18: stag019 begins implementing RGBGFX, a PNG-to-Game Boy graphics converter, for eventual integration into RGBDS.</li> <li>2016-09-05: RGBGFX is integrated into Bentley's repository.</li> <li>2017-02-23: Bentley's repository is moved to the <a href="https://github.com/rednex/rgbds">rednex</a> organization.</li> <li>2018-01-26: The codebase is relicensed under the MIT license.</li> <li>2020-09-15: The repository is moved to the <a href="https://github.com/gbdev/rgbds">gbdev</a> organization.</li> <li>2022-05-17: The <a href="https://rgbds.gbdev.io">rgbds.gbdev.io</a> website for RGBDS documentation and downloads is published.</li> <li>2025-10-31: RGBDS reaches version 1.0.0 and starts adhering to <a href="https://semver.org/">semantic versioning</a> (&quot;semver&quot;).</li>
</ul>
