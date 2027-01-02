---
title: "jtdx(1)"
name: "jtdx"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jtdx/"
description: "jtdx – Weak signal communications program."
---

<p>jtdx – Weak signal communications program.</p> <h2>SYNOPSIS</h2>
<pre><code>jtdx [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>jtdx</b> is a weak signal communications program supporting several operating modes: WSPR2, JT65, JT9, T10, FT8, FT4.</p>
<p>JTDX home page</p>
<p>https://jtdx.tech/en/</p>
<p>JTDX User’s Guide</p>
<p>https://jtdx.tech/en/videos-guides</p> <h2>OPTIONS</h2>
<p><b>--style</b>[=STYLE]</p>
<p>Forcing QT5 style to STYLE. STYLE can be Fusion (default) or Windows.</p>
<p><b>-r, --rig-name</b>[=RIGNAME]</p>
<p>Enable multiple instances of the jtdx(1) application to run concurrently. Each RIGNAME must be unique. One instance may use no RIGNAME. If this option is not supplied then only one instance of jtdx(1) may be run at any time.</p>
<p><b>-v, --version</b></p>
<p>Display the application version.</p>
<p><b>-h,--help</b></p>
<p>Display usage information.</p>
<p><b>--test-mode</b></p>
<p>When this option is provided all writable files will be placed in a special test location (~/.qttest). This option is only for application testing and is not designed for normal operations. <b>Use with caution</b>.</p> <h2>FILES</h2>
<p>Most of the following files are in a directory path containing the directory name <b>JTDX[ - RIGNAME]</b> which indicates the value of the command line option <b>--rig-name=RIGNAME</b> to indicate multiple instances of <b>jtdx</b> running concurrently. All writable files listed below are therefore unique to each concurrent instance of <b>jtdx</b>. If the <b>--rig-name</b> command line option is not supplied or the <b>RIGNAME</b> argument is not supplied then the directory paths below will have the directory <b>JTDX</b>.</p>
<p>~/.config/JTDX[ - RIGNAME].ini</p>
<p>This file stores the application configuration settings.</p>
<p>~/.local/share/JTDX[ - RIGNAME]/yyyymm_ALL.txt</p>
<p><b>ALL.txt</b> contains a record of transmitted and received messages and other activity such as frequency or band changes.</p>
<p>~/.local/share/JTDX[ - RIGNAME]/save/</p>
<p>Is the default location for saved .WAV files recorded by the application. The .WAV file save location may be changed in the applications settings dialog.</p>
<p>~/.local/share/JTDX[ - RIGNAME]/save/samples/</p>
<p>Sample .WAV files suppied with the application are found in this directory, they may be played back in the application and are referred to in the user guide tutorial sections.</p>
<p>~/.local/share/JTDX[ - RIGNAME]/cty.dat</p>
<p>This file is not required as a version of it is embedded in the application, but if you wish an updated version can be placed here. If present that version will be used in preference to the embedded version.</p>
<p>~/.local/share/JTDX[ - RIGNAME]/wsjtx.log</p>
<p>This is a plain text CSV record of logged QSOs.</p>
<p>~/.local/share/JTDX[ - RIGNAME]/wsjtx_log.adi</p>
<p>This is a record of QSOs logged in the ADIF format which is suitable for import into many Ham Radio logging programs.</p> <h2>AUTHOR</h2>
<p>Joe Taylor, K1JT, Arvo Järve, ES1JA for JTDX Changes</p> <h2>COPYING</h2>
<p><b>jtdx</b> is derivative of <b>wsjtx</b> Copyrighted © 2001 - 2015 by Joseph H. Taylor, Jr., K1JT, with contributions from additional authors. JTDX is Open Source software, licensed under the GNU General Public License (GPLv3).</p>
<p><b>jtdx</b> includes the “<b>Hamlib - Ham Radio Control Libraries</b>” software which is licensed under the GNU Lesser General Public License (LGPL). Home page https://sourceforge.net/apps/mediawiki/hamlib, sources from https://sourceforge.net/p/hamlib/code/ci/master/tree/.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
