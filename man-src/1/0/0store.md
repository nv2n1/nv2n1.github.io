---
title: "0store(1)"
name: "0store"
section: "1"
letter: "0"
url: "/docs/linux/man/1-0store/"
description: "0store – manage the implementation cache"
---

<p>0store – manage the implementation cache</p>
 <h2>SYNOPSIS</h2>
<p>0store add DIGEST DIRECTORY</p><p>0store add DIGEST ARCHIVE [ EXTRACT ]</p><p>0store audit [ DIRECTORY ... ]</p><p>0store copy DIRECTORY [ DIRECTORY ]</p><p>0store find DIGEST</p><p>0store list</p><p>0store manifest DIRECTORY [ ALGORITHM ]</p><p>0store optimise [ CACHE ]</p><pre><code>0store verify ( DIGEST | DIRECTORY )</code></pre><p>0store manage</p><h2>DESCRIPTION</h2>
<p>0store provides access to the low-level implementation cache. Normally, the cache is updated automatically using 0launch(1).</p>
 <h2>ADD</h2>
<p>To add a directory to the store (makes a copy):</p>
<p><b>0store add sha256=XXX directory</b></p>

<p>To add an archive to the store:</p>
<p><b>0store add sha256=XXX archive.tgz</b></p>

<p>To add a subdirectory of an archive to the store:</p>
<p><b>0store add sha256=XXX archive.tgz subdir</b></p>

<p>The actual digest is calculated and compared to the given one. If they don't match, the operation is rejected.</p>
 <h2>AUDIT</h2>
<p>Verifies every implementation in each of the given cache directories, or in all of the default cache directories if no arguments are given. This will detect any packages which have been tampered with since they were unpacked. If 0store itself could have been modified by an attacker, mount the suspect file-system on a known-good machine and run that machine's 0store on the mounted cache directory.</p>

<p>See the &quot;verify&quot; command below for details of the verification performed on each package.</p>
 <h2>COPY</h2>
<p>To copy an implementation (a directory with a name in the form &quot;algorithm=value&quot;), use the copy function. This is similar to performing a normal recursive directory copy followed by a <b>0store verify</b> to check that the name matches the contents. E.g.:</p>
<p><b>0store copy ~someuser/.cache/0install.net/implementations/sha256=XXX /var/cache/0install.net/implementations/</b></p>
 <h2>FIND</h2>
<p>To find the path of a stored item:</p>
<p><b>0store find sha256=XXX</b></p>
 <h2>LIST</h2>
<p>See the list of implementation caches currently configured:</p>
<p><b>0store list</b></p>
<p>To add directories to this list, add them to your 'implementation-dirs' configuration file.</p>
 <h2>MANAGE</h2>
<p>To open a window showing the contents of the cache:</p>
<p><b>0store manage</b></p>
<p>You can use this to delete versions of programs you no longer need. However, this doesn't remove any launchers you added (trying to launch the program will prompt you to download the missing files again). For that, try:</p>
<p><b>0desktop</b></p>
 <h2>MANIFEST</h2>
<p>Deprecated. Use &quot;0install digest&quot; instead.</p>
 <h2>OPTIMISE</h2>
<p>To hard-link duplicate files together to save space:</p>
<p><b>0store optimise [CACHE]</b></p>

<p>This reads in all the manifest files in the cache directory (~/.cache/0install.net/implementations by default) and looks for duplicates (files with the same permissions, modification time and digest). When it finds a pair, it deletes one and replaces it (atomically) with a hard-link to the other.</p>

<p>Implementations using the old 'sha1' algorithm are not optimised.</p>
 <h2>VERIFY</h2>
<p>To check that an item is stored correctly:</p>
<p><b>0store verify /path/to/sha256=XXX</b></p>
<p>This calculates the manifest of the directory and checks that its digest matches the directory's name. It also checks that it matches the digest of the .manifest file inside the directory. If the .manifest doesn't correspond to the current tree, it displays a list of the differences (in unified diff format).</p>
 <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the built-in help text.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>More verbose output. Use twice for even more verbose output.  </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>~/.cache/0install.net/implementations</dt> 
<dd>Cached implementations, indexed by manifest digest.  </dd> 
<dt>~/.config/0install.net/injector/implementation-dirs</dt> 
<dd>List of system cache directories, one per line.  </dd>
</dl> <h2>LICENSE</h2>
<p>Copyright (C) 2010 Thomas Leonard.</p>

<p>You may redistribute copies of this program under the terms of the GNU Lesser General Public License.</p>
 <h2>BUGS</h2>
<p>Please report bugs to the developer mailing list:</p>
<p>http://0install.net/support.html</p>
 <h2>AUTHOR</h2>
<p>The Zero Install Injector was created by Thomas Leonard.</p>
 <h2>SEE ALSO</h2>
<p>0install(1), 0launch(1), 0store-secure-add(1)</p>
<p>The Zero Install web-site:</p>
<p><b>http://0install.net</b></p>
