---
title: "git-annex-multicast(1)"
name: "git-annex-multicast"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-multicast/"
description: "git-annex-multicast – multicast file distribution"
---

<p>git-annex-multicast – multicast file distribution</p> <h2>SYNOPSIS</h2>
<pre><code>git annex multicast [options]</code></pre><h2>DESCRIPTION</h2>
<p>Multicast allows files to be broadcast to multiple receivers, typically on a single local network.</p>
<p>The uftp program is used for multicast. &lt;http://uftp-multicast.sourceforge.net/&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--gen-address</b></dt> 
 
 
<dd>Generates a multicast encryption key and stores a corresponding multicast address to the git-annex branch.</dd> 
<dt><b>--send [file]</b></dt> 
<dd>Sends the specified files to any receivers whose multicast addresses are stored in the git-annex branch.</dd> 
 
<dd>When no files are specified, all annexed files in the current directory and subdirectories are sent.</dd> 
 
<dd>The git-annex-matching-options(1) can be used to control which files to send. For example:</dd> 
 
<dd>git annex multicast send . --not --copies 2</dd> 
<dt><b>--receive</b></dt> 
<dd>Receives files from senders whose multicast addresses are stored in the git-annex brach.</dd> 
 
<dd>As each file is received, its filename is displayed. This is the filename that the sender used; the local working tree may use a different name for the file, or not contain a link to the file.</dd> 
 
<dd>This command continues running, until it is interrupted by you pressing ctrl-c.</dd> 
 
<dd>Note that the configured annex.diskreserve is not honored by this command, because <b>uftpd</b> receives the actual files, and can receive any size file.</dd> 
<dt><b>--uftp-opt=option</b> <b>-Uoption</b></dt> 
<dd>Pass an option on to the uftp/uftpd command. May be specified multiple times.</dd> 
 
<dd>For example, to broadcast at 50 Mbps:</dd> 
 
<dd>git annex multicast send -U-R -U50000</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>EXAMPLE</h2>
<p>Suppose a teacher wants to multicast files to students in a classroom.</p>
<p>This assumes that the teacher and students have cloned a git-annex repository, and both can push changes to its git-annex branch, or otherwise push changes to each-other.</p>
<p>First, the teacher runs <b>git annex multicast --gen-address; git annex sync</b></p>
<p>Next, students each run <b>git annex multicast --gen-address; git annex sync</b></p>
<p>Once all the students have generated addresses, the teacher runs <b>git annex sync</b> once more. (Now the students all have received the teacher's address, and the teacher has received all the student's addresses.)</p>
<p>Next students each run <b>git annex multicast --receive</b></p>
<p>Finally, once the students are all listening (ahem), teacher runs <b>git annex multicast --send</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>uftp(1)</p>
<p>uftpd(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
