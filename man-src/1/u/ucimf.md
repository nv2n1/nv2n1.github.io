---
title: "ucimf(1)"
name: "ucimf"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ucimf/"
description: "ucimf – unicode console input method framework"
---

<p>ucimf – unicode console input method framework</p> <h2>DESCRIPTION</h2>
<p><b>ucimf</b> is an input method framework designed for Linux unicode console.</p> <h2>FEATURE</h2><p> • Support UTF-8 <br/> • Support OpenVanilla Modules <br/> • Support PCF, TrueType Font <br/> • Provide OverSpot style compose window <br/> • Provide C/C++ API</p> <h2>BOOT PARAMETERS</h2>
<p>Framebuffer mode is needed.</p>
<p>You can add &quot;vga=XXX&quot; to LILO, GRUB, or other bootloaders to let the kernel start with proper framebuffer mode automatically. <br/> vga=785 (640x480, 16 ), vga=788 (800x600, 16 ), vga=791 (1024x768, 16 ), vga=794 (1280x1024, 16 )</p> <h2>USAGE</h2>
<p><b>ucimf</b> needs to run under an UTF-8 consle environment, please use <b>locale -a</b> to see the UTF-8 locales that your system is supported and use command like <b>export LC_ALL=zh_CN.UTF-8</b> to set up the locale.</p>
<p>To start ucimf with FbTerm, prefer to install <b>fbterm-ucimf</b> package and run <i>fbterm -i fbterm_ucimf</i>, or see <b>ucimf_start(1)</b> as an not-recommended alternate.</p>
<p>When the user is running an <i>FbTerm</i>, key combination <b>Ctrl+Space</b> is the switch of enable/disable the input method, <b>Ctrl+ShiftLeft</b> to switch to next input method, and <b>Ctrl+ShiftRight</b> to switch to next input method framework. <br/> For <i>jfbterm</i>, <b>F12</b> is the switch of enable/disable the input method, <b>F11</b> to switch to next input method, and <b>F10</b> to next input method framework.</p>
<p>If the user wishes to use Ctrl+Space and Ctrl+ShiftLeft under jfbterm, please use <b>ucimf_keyboard</b>, which maps Ctrl+Space to F12, and Ctrl+ShiftLeft to F11.</p> <h2>TABLE MANAGEMENT</h2>
<p><b>ucimf</b> use standard *.cin files directly to manage its input method tables, per-user input method tables is put in <br/> <i>~/.openvanilla/OVIMGeneric/</i>.</p>
<p>Installing or removing a table is simply copy or remove a file in that directory.</p>
<p>The order of loading table is managed by the name of the table files, for exaple you can name your tables like this: <br/> <i>01_xxx.cin</i>, <i>02_xyz.cin</i>, <i>03_aaa.cin</i>, ... <br/> ucimf will follow this order while loading input method tables.</p> <h2>SHELL ENVIRONMENT</h2>
<p><b>LC_CTYPE</b> - use <i>UTF-8</i> as to recogize characters. For example: <br/> <i>export LC_CTYPE=zh_CN.UTF-8</i></p>
<p><b>OVMODULE_DIR</b> - to customize OpenVanilla modules location at run-time. For example: <br/> <i>export OVMODULE_DIR=/usr/lib/openvanilla/</i></p> <h2>SEE ALSO</h2>
<p><b>ucimf_start</b>(1), <b>ucimf_keyboard</b>(1), <b>ucimf.conf</b>(5).</p> <h2>AUTHOR</h2>
<p>libucimf was written by Chun-Yu Lee (Mat) &lt;MatLinuxer2@gmail.com&gt; and Jim Huang &lt;jserv.tw@gmail.com&gt;.</p>
<p>This manual page was written by Aron Xu &lt;happyaron.xu@gmail.com&gt;, for the Debian project (and may be used by others).</p>
