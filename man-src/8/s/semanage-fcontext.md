---
title: "semanage-fcontext(8)"
name: "semanage-fcontext"
section: "8"
letter: "s"
url: "/docs/linux/man/8-semanage-fcontext/"
description: "semanage-fcontext – SELinux Policy Management file context tool"
---

<p>semanage-fcontext – SELinux Policy Management file context tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>semanage fcontext [-h] [-n] [-N] [-S STORE] [ --add ( -t TYPE -f FTYPE -r RANGE -s SEUSER | -e TARGET_PATH ) FILE_SPEC | --delete ( -t TYPE -f FTYPE | -e TARGET_PATH ) FILE_SPEC | --deleteall | --extract | --list [-C] | --modify ( -t TYPE -f FTYPE -r RANGE -s SEUSER | -e TARGET_PATH ) FILE_SPEC ]</code></pre><h2>DESCRIPTION</h2>
<p>semanage is used to configure certain elements of SELinux policy without requiring modification to or recompilation from policy sources. <b>semanage fcontext</b> is used to manage the default file system labeling on an SELinux system. This command maps file paths using regular expressions to SELinux labels.</p>
<p>FILE_SPEC may contain either a fully qualified path, or a Perl compatible regular expression (PCRE), describing fully qualified path(s). The only PCRE flag in use is PCRE2_DOTALL, which causes a wildcard '.' to match anything, including a new line. Strings representing paths are processed as bytes (as opposed to Unicode), meaning that non-ASCII characters are not matched by a single wildcard.</p>
<p>Note, that file context definitions specified using 'semanage fcontext' (i.e. local file context modifications stored in file_contexts.local) have higher priority than those specified in policy modules. This means that whenever a match for given file path is found in file_contexts.local, no other file context definitions are considered. Entries in file_contexts.local are processed from most recent one to the oldest, with first match being used (as opposed to the most specific match, which is used when matching other file context definitions). All regular expressions should therefore be as specific as possible, to avoid unintentionally impacting other parts of the filesystem.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h, --help</i></dt> 
<dd>Show this help message and exit</dd> 
<dt><i>-n, --noheading</i></dt> 
<dd>Do not print heading when listing the specified object type</dd> 
<dt><i>-N, --noreload</i></dt> 
<dd>Do not reload policy after commit</dd> 
<dt><i>-C, --locallist</i></dt> 
<dd>List local customizations</dd> 
<dt><i>-S STORE, --store STORE</i></dt> 
<dd>Select an alternate SELinux Policy Store to manage</dd> 
<dt><i>-a, --add</i></dt> 
<dd>Add a record of the specified object type</dd> 
<dt><i>-d, --delete</i></dt> 
<dd>Delete a record of the specified object type</dd> 
<dt><i>-m, --modify</i></dt> 
<dd>Modify a record of the specified object type</dd> 
<dt><i>-l, --list</i></dt> 
<dd>List records of the specified object type</dd> 
<dt><i>-E, --extract</i></dt> 
<dd>Extract customizable commands, for use within a transaction</dd> 
<dt><i>-D, --deleteall</i></dt> 
<dd>Remove all local customizations</dd> 
<dt><i>-e TARGET_PATH, --equal TARGET_PATH</i></dt> 
<dd>Substitute FILE_SPEC with TARGET_PATH for file label lookup. This is used with fcontext. Requires source and target path arguments to be path prefixes and does not support regular expressions. The context labeling for the target subtree is made equivalent to that defined for the source. Note that substitution based on another substitution does not work.</dd> 
<dt><i>-f [{a,f,d,c,b,s,l,p}], --ftype [{a,f,d,c,b,s,l,p}]</i></dt> 
<dd>File Type. This is used with fcontext. Requires a file type as shown in the mode field by ls, e.g. use 'd' to match only directories or 'f' to match only regular files. The following file type options can be passed: f (regular file),d (directory),c (character device), b (block device),s (socket),l (symbolic link),p (named pipe). If you do not specify a file type, the file type will default to &quot;all files&quot;.  </dd> 
<dt><i>-s SEUSER, --seuser SEUSER</i></dt> 
<dd>SELinux user name</dd> 
<dt><i>-t TYPE, --type TYPE</i></dt> 
<dd>SELinux Type for the object</dd> 
<dt><i>-r RANGE, --range RANGE</i></dt> 
<dd>MLS/MCS Security Range (MLS/MCS Systems only) SELinux Range for SELinux login mapping defaults to the SELinux user record range. SELinux Range for SELinux user defaults to s0.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre><i>Remember to run restorecon after you set the file context</i>
Add file-context httpd_sys_content_t for everything under /web
# semanage fcontext -a -t httpd_sys_content_t &quot;/web(/.*)?&quot;
# restorecon -R -v /web
Substitute /home1 with /home when setting file context
i.e. label everything under /home1 the same way /home is labeled
# semanage fcontext -a -e /home /home1
# restorecon -R -v /home1
If you substitute /home2 with /home1 from the example above it will not work. You must use direct substitution
# semanage fcontext -a -e /home /home2
# restorecon -R -v /home2
For home directories under top level directory, for example /disk6/home,
execute the following commands.
# semanage fcontext -a -t home_root_t &quot;/disk6&quot;
# semanage fcontext -a -e /home /disk6/home
# restorecon -R -v /disk6
Add file-context with MLS range s0:c0.c255 for /secure directory (MLS/MCS systems only)
# semanage fcontext -a -t admin_home_t -r s0:c0.c255 &quot;/secure(/.*)?&quot;
# restorecon -R -F -v /secure
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8), <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8), <b><a href="/docs/linux/man/8-restorecon/">restorecon</a></b>(8), <b><a href="/docs/linux/man/5-selabel_file/">selabel_file</a></b>(5)</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Daniel Walsh &lt;dwalsh@redhat.com&gt;</p>
