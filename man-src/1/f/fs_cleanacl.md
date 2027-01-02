---
title: "fs_cleanacl(1)"
name: "fs_cleanacl"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fs_cleanacl/"
description: "fs_cleanacl – Remove obsolete entries from an ACL"
---

<p>fs_cleanacl – Remove obsolete entries from an ACL</p> <h2>SYNOPSIS</h2>
<p>fs cleanacl [-path &lt;dir/file path&gt;+] [-help]</p><p>fs cl [-p &lt;dir/file path&gt;+] [-h]</p><h2>DESCRIPTION</h2>
<p>The <b>fs cleanacl</b> command removes from the access control list (ACL) of each specified directory or file any entry that refers to a user or group that no longer has a Protection Database entry. Such an entry appears on the ACL as an AFS user ID number (UID) rather than a name, because without a Protection Database entry, the File Server cannot translate the UID into a name.</p>
<p>Cleaning access control lists in this way not only keeps them from becoming crowded with irrelevant information, but also prevents the new possessor of a recycled AFS UID from obtaining access intended for the former possessor of the AFS UID. (Note that recycling UIDs is not recommended in any case.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-path</b> &lt;<i>dir/file path</i>&gt;+</dt> 
<dd>Names each directory for which to clean the ACL (specifying a filename cleans its directory's ACL). If this argument is omitted, the current working directory's ACL is cleaned. <p>Specify the read/write path to each directory, to avoid the failure that results from attempting to change a read-only volume. By convention, the read/write path is indicated by placing a period before the cell name at the pathname's second level (for example, <i>/afs/.example.com</i>). For further discussion of the concept of read/write and read-only paths through the filespace, see the <b>fs mkmount</b> reference page.</p> </dd> 
<dt><b>-help</b></dt> 
<dd>Prints the online help for this command. All other valid options are ignored.</dd>
</dl> <h2>OUTPUT</h2>
<p>If there are no obsolete entries on the ACL, the following message appears:</p>

<pre>   Access list for &lt;path&gt; is fine.
</pre>
<p>Otherwise, the output reports the resulting state of the ACL, following the header</p>

<pre>   Access list for &lt;path&gt; is now
</pre>
<p>At the same time, the following error message appears for each file in the cleaned directories:</p>

<pre>   fs: '&lt;filename&gt;': Not a directory
</pre> <h2>EXAMPLES</h2>
<p>The following example illustrates the cleaning of the ACLs on the current working directory and two of its subdirectories. Only the second subdirectory had obsolete entries on it.</p>

<pre>   % fs cleanacl -path . ./reports ./sources
   Access list for . is fine.
   Access list for ./reports is fine.
   Access list for ./sources is now
   Normal rights:
      system:authuser rl
      pat rlidwka
</pre> <h2>PRIVILEGE REQUIRED</h2>
<p>The issuer must have the &quot;a&quot; (administer) permission on each directory's ACL (or the ACL of each file's parent directory); the directory's owner and the members of the system:administrators group have the right implicitly, even if it does not appear on the ACL.</p> <h2>SEE ALSO</h2>
<p><b>fs_listacl</b>(1), <b>fs_mkmount</b>(1)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
