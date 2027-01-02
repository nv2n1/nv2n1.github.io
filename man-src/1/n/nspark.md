---
title: "nspark(1)"
name: "nspark"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nspark/"
description: "nspark – unpack Archimedes archives"
---

<p>nspark – unpack Archimedes archives</p> <h2>SYNOPSIS</h2>
<pre><code>nspark [ options ] archive [ file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Nspark</b> can unpack the specified Archimedes-format <b>archive,</b> list its contents or tests its integrity.</p>
<p>Nspark's main features are:</p>
<p>o Supports all archive methods used by !Spark 1 and 2. The old version didn't support &quot;Squashing&quot; and used to handle &quot;Compressed&quot; archives by using the UNIX uncompress program. The new version supports both these and has them built-in, allowing easier porting to other OS's.</p>
<p>o Supports ArcFS format archives.</p>
<p>o Supports Cyclic Redundancy Checking (CRC). The integrity of an archive can now be checked without having to unarchive it.</p>
<p>o Supports verbose option to allow archive file details to be displayed (time/date or exec/load address, size, type).</p>
<p>o Supports selective file unarchiving, so the whole archive needn't be unarchived if not all the files are wanted).</p>
<p>o Supports user-prompting before overwriting a file, allowing the user to either (1) overwrite the file, (2) overwrite all the files, (3) unarchive the file to a different name, or (4) not to unarchive the file at all.</p>
<p>o Supports file-stamping so the date and time of the file, when unarchived, matches the date and time it was archived (not 4.2BSD or SysV.2 as these systems lack vital library functions).</p>
<p>I have not included support for creating !Spark archives, and I am not really sure if I need to as: (1) !Spark for RISC OS is cheap (#5.99 from David Pilling), (2) !SparkPlug can unpack archives created with zip (which is available in source form for UNIX, VMS and MSDOS), and (3) it's a lot of work. Let me know what you think.</p>
<p><i>Options:</i></p>
<dl> 
<dt>-x</dt> 
<dd>Extract the given <b>file,</b> or all files if none are specified.</dd> 
<dt>-u</dt> 
<dd>Equivalent to -x.</dd> 
<dt>-t</dt> 
<dd>Test archive integrity by simulating extraction and checking the CRCs (Cyclic Redundancy Checks).</dd> 
<dt>-l</dt> 
<dd>List archive contents.</dd> 
<dt>-q</dt> 
<dd>Quiet. Displays less information when listing, testing or extracting.</dd> 
<dt>-f</dt> 
<dd>Force file overwrite if a file already exists with the same name as the one being extracted. If not using -f then you are prompted whether you want to overwrite the original, skip this file, give it a different name, or overwrite this and all others that already exist.</dd> 
<dt>-s</dt> 
<dd>No filestamp. Does not set the timestamp when extracting files.</dd> 
<dt>-v</dt> 
<dd>Verbose. Gives full details when listing or extracting archives.</dd> 
<dt>-p&lt;pass&gt;</dt> 
<dd>Password. Specifies the password used to garble the archive.</dd> 
<dt>-R</dt> 
<dd>Retry if archive is corrupt. If a bad header is found then nspark will search the archive until another header if found, rather than giving up.</dd> 
<dt>-L&lt;name&gt;</dt> 
<dd>Set name of log file to <b>name.</b></dd> 
<dt>-T</dt> 
<dd>Append file type to name, in the same way as Tar or NFS. For example Text files (filetype &amp;FFF) have ,fff appended when extracted.</dd> 
<dt>-C</dt> 
<dd>Create lowercase filenames. Useful on machines where the case of filenames is significant (eg. UNIX), this option forces all extracted filenames to be lowercase.</dd> 
<dt>-V</dt> 
<dd>Display version number.</dd>
</dl> <h2>BUGS</h2>
<p>The DOS version does not time/date stamp directories.</p> <h2>NOTES</h2>
<p><b>Nspark</b> is in the public domain. It is currently being maintained by James Woodcock (james_woodcock@yahoo.co.uk).</p> <h2>SEE ALSO</h2>
<p>arcfs(5), spark(5).</p> <h2>AUTHOR</h2>
<p>Andy Duplain, BT Customer Systems, Brighton, UK. (duplain@btcs.bt.co.uk)</p> <h2>CONTRIBUTORS</h2>
<p>Improvements from version 1.5, including ArcFS support, by Andrew Brooks (arb@compl.ancs.ac.uk).</p>
<p>Manual pages originally supplied by Duncan (m91dps@ecs.oxford.ac.uk).</p>
<p>Suggestions for improvement by Tom Tromey (tromey@busco.lanl.gov).</p>
<p>Windows NT support by Alun Jones (auj@aber.ac.uk).</p>
<p>Previously maintained by arb (arb@comp.lancs.ac.uk).</p>
