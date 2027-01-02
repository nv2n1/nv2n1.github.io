---
title: "calife.auth(5)"
name: "calife-auth"
section: "5"
letter: "c"
url: "/docs/linux/man/5-calife-auth/"
description: "calife.auth – format of the calife authorization file"
---

<p><code>calife.auth</code> – format of the calife authorization file</p> <h2>DESCRIPTION</h2>
<p>The <code>calife.auth</code> files are files consisting of newline separated records, one per user, containing three colon (``:'') separated fields. These fields are as follows:</p> <dl> 
<dt><var>name</var></dt> 
<dd>User's login name / <var>@group /</var> <var>%group</var>.</dd> 
<dt><var>shell</var></dt> 
<dd>User's shell</dd> 
<dt><var>user1,user2,...,usern</var></dt> 
<dd>List of logins allowed for the user name</dd>
</dl> <p>The <var>name</var> field is the login used to access the computer account.</p>
<p>The login name must never begin with a hyphen (``-''); also, it is strongly suggested that neither upper-case characters or dots (``.'') be part of the name, as this tends to confuse mailers. No field may contain a colon (``:'') as this has been used historically to separate the fields in the user database.</p>
<p>One alternative syntax is to use <var>@group</var> to specify that any user in the given <var>group</var> is allowed to use <code>calife</code> to become root. Alternative syntax using <var>%group</var> is also allowed just like <code>sudo</code>.</p>
<p>The <var>shell</var> field is the command interpreter the user prefers. If there is nothing in the <var>shell</var> field, the user's current shell as found in the (/etc/passwd) file is assumed.</p>
<p>If the <var>shell</var> field is '*', then the account is considered as <var>locked</var> and access is denied.</p>
<p>If the third parameter is specified, it is assumed to be the list of login the current user has the right to become. It enables use of <code>calife</code> for non-root only accounts.</p>
<p><code>calife.auth</code> is placed in <var>/etc</var>.</p> <h2>EXAMPLE</h2> <pre># calife.auth-dist
#
# Format
#
# name[:shell_to_be_run][:user1,user2,usern]
#
fcb
roberto:/bin/tcsh
pb::guest,blaireau
%wheel</pre> <h2>SEE ALSO</h2>
<p>calife(1), <a href="/docs/linux/man/1-su/">su</a>(1)</p> <h2>HISTORY</h2>
<p>A <code>calife.auth</code> file format appeared in DG/UX and SunOS, written for Antenne 2 in 1991. It has evolved with the extra shell specification. The login list was reintroduced in 2.7.</p> <h2>AUTHOR</h2>
<p>Ollivier Robert &lt;roberto@keltia.frmug.fr.net&gt;</p>
