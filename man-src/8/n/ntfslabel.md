---
title: "ntfslabel(8)"
name: "ntfslabel"
section: "8"
letter: "n"
url: "/docs/linux/man/8-ntfslabel/"
description: "ntfslabel – display/change the label on an ntfs file system"
---

<p>ntfslabel – display/change the label on an ntfs file system</p> <h2>SYNOPSIS</h2>
<pre><code>ntfslabel [options] device
  [new-label]</code></pre><h2>DESCRIPTION</h2>
<p><b>ntfslabel</b> will display or change the file system label on the ntfs file system located on <i>device</i>. It can also change the serial number of the <i>device</i>.</p>
<p>If the optional argument <i>new-label</i> is not present, and no option is present, <b>ntfslabel</b> will simply display the current file system label.</p>
<p>If the optional argument <i>new-label</i> is present, then <b>ntfslabel</b> will set the file system label to be <i>new-label</i>. NTFS file system labels can be at most 128 Unicode characters long; if <i>new-label</i> is longer than 128 Unicode characters, <b>ntfslabel</b> will truncate it and print a warning message.</p>
<p>It is also possible to set the file system label using the <b>-L</b> option of <b><a href="/docs/linux/man/8-mkntfs/">mkntfs</a></b>(8) during creation of the file system.</p> <h2>OPTIONS</h2>
<p>Below is a summary of all the options that <b>ntfslabel</b> accepts. Nearly all options have two equivalent names. The short name is preceded by <b>-</b> and the long name is preceded by <b>--</b>. Any single letter options, that don't take an argument, can be combined into a single command, e.g. <b>-fv</b> is equivalent to <b>-f -v</b>. Long named options can be abbreviated to any unique prefix of their name.</p>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>This will override some sensible defaults, such as not working with a mounted volume. Use this option with caution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show a list of options with a brief description of each one.</dd> 
<dt><b>--new-serial</b>[<i>=ssssssssssssssss</i>], or</dt> 
 
<dt><b>--new-half-serial</b>[<i>=ssssssss</i>]</dt> 
<dd>Set a new serial number to the device, either the argument value, or a random one if no argument is given. The serial number is a 64 bit number, represented as a sixteen-digit hexadecimal number, used to identify the device during the mounting process. As a consequence, two devices with the same serial number cannot be mounted at the same time on the same computer. This is not the volume UUID used by Windows to locate files which have been moved to another volume. <p>The option --new-half-serial only changes the upper part of the serial number, keeping the lower part which is used by Windows unchanged. In this case the optional argument is an eight-digit hexadecimal number.</p>  </dd> 
<dt><b>-n</b>, <b>--no-action</b></dt> 
<dd>Don't actually write to disk.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Reduce the amount of output to a minimum.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase the amount of output that <b>ntfslabel</b> prints. The label and the serial number are displayed.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Show the version number, copyright and license for <b>ntfslabel</b>.</dd>
</dl> <h2>BUGS</h2>
<p>There are no known problems with <b>ntfslabel</b>. If you find a bug please send an email describing the problem to the development team: <br/> ntfs-3g-devel@lists.sf.net</p> <h2>AUTHORS</h2>
<p><b>ntfslabel</b> was written by Matthew J. Fanto, with contributions from Anton Altaparmakov and Richard Russon. It was ported to ntfs-3g by Erik Larsson.</p> <h2>AVAILABILITY</h2>
<p><b>ntfslabel</b> is part of the <b>ntfs-3g</b> package and is available from: <br/> https://github.com/tuxera/ntfs-3g/wiki/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkntfs/">mkntfs</a></b>(8), <b><a href="/docs/linux/man/8-ntfsprogs/">ntfsprogs</a></b>(8)</p>
