---
title: "megatools(1)"
name: "megatools"
section: "1"
letter: "m"
url: "/docs/linux/man/1-megatools/"
description: "megatools – Mega.nz command line tools"
---

<p>megatools – Mega.nz command line tools</p> <h2>SYNOPSIS</h2>
<pre><code>megatools df [--free|--total|--used] [--mb|--gb|-h]
megatools ls [-e] [-h] [--header] [-l] [-R] [-n] [&lt;remotepaths&gt;...]
megatools test [-f|-d] &lt;remotepaths&gt;...
megatools export &lt;remotepaths&gt;...
megatools put [--no-progress] [--path &lt;remotepath&gt;] &lt;paths&gt;...
megatools mkdir &lt;remotepaths&gt;...
megatools mkdir /Contacts/&lt;contactemail&gt;
megatools get [--no-progress] [--path &lt;path&gt;] &lt;remotepaths&gt;...
megatools get --path - &lt;remotefile&gt;
megatools copy [-n] [--no-progress] --local &lt;path&gt; --remote &lt;remotepath&gt;
megatools copy [-n] [--no-progress] --download --local &lt;path&gt; --remote &lt;remotepath&gt;
megatools rm &lt;remotepaths&gt;...
megatools rm /Contacts/&lt;contactemail&gt;
megatools dl [--no-progress] [--path &lt;path&gt;] &lt;links&gt;...
megatools dl --path - &lt;filelink&gt;
megatools reg [--scripted] --register --email &lt;email&gt; --name &lt;realname&gt; --password &lt;password&gt;
megatools reg [--scripted] --verify &lt;state&gt; &lt;link&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Megatools is a collection of programs for accessing Mega service from a command line of your desktop or server.</p>
<p>Megatools allow you to copy individual files as well as entire directory trees to and from the cloud. You can also perform streaming downloads for example to preview videos and audio files, without needing to download the entire file.</p>
<p>Megatools are robust and optimized for fast operation - as fast as Mega servers allow. Memory requirements and CPU utilization are kept at minimum.</p>
<p>You can register account using a <b>megatools-reg</b>(1) tool, with the benefit of having true control of your encryption keys.</p>
<p>Mega website can be found at ⟨https://mega.nz⟩.</p>
<p>Megatools can be downloaded at ⟨https://xff.cz/megatools/⟩</p> <h2>TOOLS OVERVIEW</h2>
<dl> 
<dt><b>megatools-reg</b>(1)</dt> 
<dd>Register and verify a new mega account</dd> 
<dt><b>megatools-df</b>(1)</dt> 
<dd>Show your cloud storage space usage/quota</dd> 
<dt><b>megatools-ls</b>(1)</dt> 
<dd>List all remote files</dd> 
<dt><b>megatools-test</b>(1)</dt> 
<dd>Test for existence of files or folders</dd> 
<dt><b>megatools-export</b>(1)</dt> 
<dd>Create public links for remote files</dd> 
<dt><b>megatools-mkdir</b>(1)</dt> 
<dd>Create remote directory</dd> 
<dt><b>megatools-rm</b>(1)</dt> 
<dd>Remove remote file or directory</dd> 
<dt><b>megatools-put</b>(1)</dt> 
<dd>Upload individual files</dd> 
<dt><b>megatools-get</b>(1)</dt> 
<dd>Download individual files</dd> 
<dt><b>megatools-dl</b>(1)</dt> 
<dd>Download file from a &quot;public&quot; Mega link (doesn’t require login)</dd> 
<dt><b>megatools-copy</b>(1)</dt> 
<dd>Upload or download a directory tree</dd>
</dl> <h2>CONFIGURATION FILES</h2>
<p>See <b><a href="/docs/linux/man/5-megarc/">megarc</a></b>(5) for information about mega configuration file.</p>
<p>Each of the individual tools have help that can be accessed using --help parameter.</p> <h2>SESSION CACHE</h2>
<p>If you modify cloud filesystem from the Mega.nz website or from another computer, you’ll need to refresh your session cache. This can be done by using the --reload option to any tool, or by waiting for a cache timeout (default timeout is set to 10 minutes).</p> <h2>REMOTE FILESYSTEM</h2>
<p>Mega.nz filesystem is represented as a tree of nodes of various types. Nodes are identified by a 8 character node handles (eg. 7Fdi3ZjC). Structure of the filesystem is not encrypted.</p>
<p>Megatools maps node tree structure to a traditional filesystem paths (eg. /Root/SomeFile.DAT).</p>
<p><b>NOTE</b>: By the nature of Mega.nz storage, several files in the directory can have the same name. To allow access to such files, the names of conflicting files are extended by appending dot and their node handle like this:</p>

<pre>/Root/conflictingfile
/Root/conflictingfile.7Fdi3ZjC
/Root/conflictingfile.mEU23aSD</pre>
<p>You need to be aware of several special folders:</p>
<dl> 
<dt>/Root</dt> 
<dd>Writable directory representing the root of the filesystem.</dd> 
<dt>/Trash</dt> 
<dd>Trash directory where Mega.nz web client moves deleted files. This directory is not used by megatools when removing files.</dd> 
<dt>/Inbox</dt> 
<dd>Not sure.</dd> 
<dt>/Contacts</dt> 
<dd>Directory containing subdirectories representing your contacts list. If you want to add contacts to the list, simply create subdirectory named after the contact you want to add.</dd> 
<dt>/Contacts/&lt;email&gt;</dt> 
<dd>Directories representing individual contacts in your contacts list. These directories contain folders that others shared with you. All shared files are read-only, at the moment.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>megatools</b>(1), <b><a href="/docs/linux/man/5-megarc/">megarc</a></b>(5), <b>megatools-df</b>(1), <b>megatools-dl</b>(1), <b>megatools-get</b>(1), <b>megatools-ls</b>(1), <b>megatools-mkdir</b>(1), <b>megatools-put</b>(1), <b>megatools-reg</b>(1), <b>megatools-rm</b>(1), <b>megatools-copy</b>(1).</p> <h2>MEGATOOLS</h2>
<p>Part of the <b>megatools</b>(1) suite of commands.</p> <h2>BUGS</h2>
<p>There is no upstream support for bugreports and feature requests. But you can send code patches to megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ to get them integrated into upstream repository.</p> <h2>AUTHOR</h2>
<p>Megatools was written by Ondrej Jirman &lt; megatools@xff.cz ⟨mailto:megatools@xff.cz⟩ &gt;, 2013-2022.</p>
<p>Official website is ⟨https://xff.cz/megatools/⟩.</p>
