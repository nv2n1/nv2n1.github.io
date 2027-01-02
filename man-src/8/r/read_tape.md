---
title: "read_tape(8)"
name: "read_tape"
section: "8"
letter: "r"
url: "/docs/linux/man/8-read_tape/"
description: "read_tape – Reads volume dumps from a backup tape to a file"
---

<p>read_tape – Reads volume dumps from a backup tape to a file</p> <h2>SYNOPSIS</h2>
<pre><code>read_tape -tape &lt;tape device&gt;
-restore &lt;# of volumes to restore&gt;
-skip &lt;# of volumes to skip&gt;
-file &lt;filename&gt; [-scan] [-noask] [-label]
[-vheaders] [-verbose] [-help]</code></pre><h2>DESCRIPTION</h2>
<p><b>read_tape</b> reads an OpenAFS backup tape and prompts for each dump file to save. This command does not require any OpenAFS infrastructure. This command does not need an OpenAFS client or server to be available, which is not the case with the <b>backup</b>(8) command.</p>
<p>The dump files will be named for the Read/Write name of the volume restored. After saving each dump file, <b>vos restore</b> or <b>restorevol</b> can be used to restore the volume into AFS and non-AFS space respectively.</p>
<p><b>read_tape</b> reads the tape while skipping the specified number of volumes. After that, it restores the specified number of volumes. <b>read_tape</b> doesn't rewind the tape so that it may be used multiple times in succession.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-tape</b> &lt;<i>tape device</i>&gt;</dt> 
<dd>Specifies the tape device from which to restore.</dd> 
<dt><b>-restore</b> &lt;<i># of volumes to restore</i>&gt;</dt> 
<dd>Specifies the number of volumes to restore from tape.</dd> 
<dt><b>-skip</b> &lt;<i># of volumes to skip</i>&gt;</dt> 
<dd>Specifies the number of volumes to skip before starting the restore.</dd> 
<dt><b>-file</b> &lt;<i>filename</i>&gt;</dt> 
<dd>Specifies an alternate name for the restored volume dump file rather than the default of the volume name.</dd> 
<dt><b>-scan</b></dt> 
<dd>Scans the tape.</dd> 
<dt><b>-noask</b></dt> 
<dd>Doesn't prompt for each volume.</dd> 
<dt><b>-label</b></dt> 
<dd>Displays the full dump label.</dd> 
<dt><b>-vheaders</b></dt> 
<dd>Displays the full volume headers.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Produces on the standard output stream a detailed trace of the command's execution. If this argument is omitted, only warnings and error messages appear.</dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will read the third through fifth volumes from the tape device /dev/tape without prompting:</p>

<pre>   % read_tape -tape /dev/tape -skip 2 -restore 3 -noask
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have access to read and write to the specified tape device.</p> <h2>SEE ALSO</h2>
<p><b>backup</b>(8), <b>restorevol</b>(1), <b>vos_restore</b>(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
