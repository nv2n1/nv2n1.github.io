---
title: "unl0kr(1)"
name: "unl0kr"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unl0kr/"
description: "UNL0KR – LVGL based initramfs disk unlocker"
---

<p>UNL0KR – LVGL based initramfs disk unlocker</p> <h2>SYNOPSIS</h2>
<pre><code>unl0kr [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>UNL0KR is a disk unlocker for the initramfs based on LVGL. By using LVGL and rendering directly to the framebuffer it can work without relying on GPU hardware acceleration. This makes for much more managable initramfs sizes.</p>
<p>Unl0kr utilises the CRYPTTAB_TRIED variable. Upon completion, the entered password is printed to STDOUT. All other output happens on STDERR.</p> <h2>OPTIONS</h2> <h3>Optional</h3>
<p><b>-m, --message</b></p>
<p>A message that will be displayed to a user.</p><p><b>-C, --config-override</b></p><p>Path to a config override file. Can be supplied multiple times. Config files are merged in the following order:</p>
<ul> <li>/usr/share/unl0kr/unl0kr.conf</li> <li>/usr/share/unl0kr/unl0kr.conf.d/* (alphabetically)</li> <li>/etc/unl0kr.conf</li> <li>/etc/unl0kr.conf.d/* (alphabetically)</li> <li>Override files (in supplied order)</li>
</ul><p><b>-g, --geometry=NxM[@X,Y]</b></p><p>Force a display size of N horizontal times M vertical pixels, offset horizontally by X pixels and vertically by Y pixels.</p><p><b>-d --dpi=N</b></p><p>Override the display's DPI value.</p><p><b>-h, --help</b></p><p>Print this message and exit.</p><p><b>-n</b></p><p>Do not append a newline character to a password.</p><p><b>-v, --verbose</b></p><p>Enable more detailed logging output on STDERR.</p><p><b>-V, --version</b></p><p>Print the unl0kr version and exit.</p> <h2>EXAMPLES</h2>
<p><b>Decrypt /dev/sda1 to name &quot;root&quot;</b></p>
<p>CRYPTTAB_SOURCE=&quot;/dev/sda1&quot; CRYPTTAB_TRIED=&quot;0&quot; unl0kr | cryptsetup --perf-no_read_workqueue --perf-no_write_workqueue open &quot;/dev/sda1&quot; root -</p> <h2>SEE ALSO</h2>
<p><b>unl0kr.conf</b>(5)</p> <h2>AUTHORS</h2>
<p><b>Undef</b> &lt;debian@undef.tools&gt;</p>
