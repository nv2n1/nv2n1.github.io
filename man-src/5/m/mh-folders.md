---
title: "mh-folders(5)"
name: "mh-folders"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mh-folders/"
description: "mh-folders – storage format used by nmh message system"
---

<p>mh-folders – storage format used by nmh message system</p> <h2>DESCRIPTION</h2>
<p><b>nmh</b> stores messages in the files and directories of the host filesystem according to the following rules:</p>
<p><b>one folder per directory</b></p>
<p>An <b>nmh</b> folder corresponds to a directory. There are no limits on folder names beyond those of the host filesystem.</p>
<p><b>one message per file</b></p>
<p>The file name is a positive integer. Other files containing metadata or arbitrary names can exist in a folder; while the preference is that non-message files begin with “.”, all files that are not positive integers <i>must</i> be ignored by an <b>MH</b>-compatible implementation. However, implementations are free to indicate to the user the existence of non-message files that are not prefixed with a “.”.</p><p>The filename for a new message is one greater than the highest numbered message in the folder; its full path can be accessed by the pseudo-sequence <i>new</i> (e.g., <b>mhpath</b> <i>new</i>). New messages are <i>only</i> permitted to be added to a folder at the end of the message number range.</p>
<p>To add a new message to a folder, the recommended sequence is:</p>
<ul> <li>Create a temporary file in the desired folder.</li> <li>Attempt to link the temporary file to the new message number.</li> <li>If successful, remove the temporary file. If the link fails, increment the message number and try again.</li>
</ul><p><b>context</b></p><p>There is one context file. Its default location is in the user's Path and its default name is <i>context</i>, but these can be overridden by the $MHCONTEXT environment variable. <b>context</b> has the following format:</p>
<p><b>Current-Folder: +</b><i>folder</i></p>
<p><b>atr-</b><i>sequence-path</i><b>: </b><i>m[-n] [...]</i></p>
<p>where <i>folder</i> is the directory name of the current folder. Lines beginning with “atr” are used for private sequences. <i>sequence</i> is the name of the private sequence, <i>path</i> is the full path to the folder with the private sequence, and <i>m[-n]</i> is a message number or range of message numbers in the sequence.</p> <p><b>sequences</b></p>
<p>There is one sequences file in each <b>nmh</b> folder. Its default name is <i>.mh_sequences</i>, but this can be overridden by the “mh-sequences” profile entry. <b>sequences</b> has the following format:</p>
<p><b>sequence: </b><i>m[-n] [...]</i></p>
<p>showing the (possibly empty) message numbers and/or ranges of message numbers in each sequence. The <b>cur</b> sequence has at most just a single message number, not a range.</p>
<p>Sequence names have a maximum size of 998 characters. Each line is also limited to a maximum of 998 characters, but RFC 822 continuation rules apply; sequences can be continued across multiple lines by prefixing continuation lines with a whitespace character.</p>
<p>If an implementation finds messages in a sequence that do not exist, the sequence file should be updated to remove the missing messages from the sequence. If a sequence contains no messages, it should be removed from the sequence file. The exception to this is the <b>cur</b> sequence, which can refer to a nonexistent message.</p> <h3>Locking</h3>
<p><b>nmh</b> programs read and write the context and sequences files, and lock these files when accessing them. There should not be a need to access these files directly; instead, programs such as <b>flist</b>, <b>folder</b>, <b>mark</b>, <b>pick</b>, and <b>rcvstore</b> should be used to query and update their contents. Any program outside of <b>nmh</b> that accesses these files must be sure to lock them using the same locking method as <b>nmh</b>. The default data locking method is selected when <b>nmh</b> is configured and can be accessed as a string using <b>mhparam datalocking</b>. By default, fcntl locking is used, but this may be overridden by the <b>datalocking</b> profile entry.</p>
<p>A second, possibly different, locking method is used by <i><a href="/docs/linux/man/1-inc/">inc</a></i>(1) when accessing the user's mail spool file or by <b>nmh</b> programs that open any mbox file. This locking method can be overridden when <b>nmh</b> is configured, or in the <b>nmh</b> mts configuration file, and can be accessed as a string using <b>mhparam spoollocking</b>. By default, kernel-level locking is used if appropriate for the platform, and it is for popular platforms. That default should also be the same as used by the <b>mail</b> program, if provided on the platform.</p> <h3>Naming</h3>
<p><b>nmh</b> folders can be given arbitrary names, with one exception: folders should not be given all-numeric names. This limitation results from <b>nmh</b> messages themselves being stored in numerically named files -- allowing folders to be named similarly would make <b>nmh</b> slower, and introduce usage ambiguities.</p> <h2>FILES</h2>
<dl> 
<dt>&lt;mh-dir&gt;/context</dt> 
<dd>The user's context.</dd> 
<dt>$MHCONTEXT</dt> 
<dd>Overrides the above context.</dd> 
<dt>&lt;folder&gt;/.mh-sequences</dt> 
<dd>Public sequences for &lt;folder&gt;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-flist/">flist</a></i>(1), <i><a href="/docs/linux/man/1-folder/">folder</a></i>(1), <i><a href="/docs/linux/man/1-mail/">mail</a></i>(1), <i><a href="/docs/linux/man/1-mark/">mark</a></i>(1), <i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1), <i><a href="/docs/linux/man/1-mhpath/">mhpath</a></i>(1), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5), <i><a href="/docs/linux/man/5-mh-sequence/">mh-sequence</a></i>(5), <i><a href="/docs/linux/man/5-mh-tailor/">mh-tailor</a></i>(5), <i><a href="/docs/linux/man/1-pick/">pick</a></i>(1), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1)</p>
