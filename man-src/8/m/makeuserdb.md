---
title: "makeuserdb(8)"
name: "makeuserdb"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makeuserdb/"
description: "makeuserdb – create /etc/courier/userdb"
---

<p>makeuserdb – create /etc/courier/userdb</p> <h2>SYNOPSIS</h2>
<p>makeuserdb [-f filename]</p><p>pw2userdb</p><p>vchkpw2userdb [--vpopmailhome=dir] [--todir=dir]</p><h2>DESCRIPTION</h2>
<p><b>makeuserdb</b> creates /etc/courier/userdb.dat from the contents of /etc/courier/userdb. /etc/courier/userdb's contents are described later in this document. Maildrop, Courier, and other applications use /etc/courier/userdb.dat as a substitute/complement for your system password file. The usual purpose for /etc/courier/userdb.dat is to specify &quot;virtual&quot; accounts - accounts that do not have an associated system login. Usually (but not necessarily) all virtual accounts share the same system userid. /etc/courier/userdb.dat may also replace your system password file. Because the system password file is a text file, when there's a large number of accounts it will be significantly faster to search @userdb.dat@, which is a binary database, instead of a flat text file that the system password file usually is.</p>
<p>The <b>makeuserdb</b> command can be safely executed during normal system activity.</p>
<p>The <b>-f</b> option creates <i>filename</i>.dat from <i>filename</i>, instead of the default /etc/courier/userdb.dat from /etc/courier/userdb.</p> <h3>Format of /etc/courier/userdb</h3>
<p>/etc/courier/userdb is a plain text file that can be created using any text editor. Blank lines are ignored. Lines that start with the # character are comments, and are also ignored. Other lines define properties of a single &quot;account&quot;, one line per account. /etc/courier/userdb may be a directory instead of a plain file. In that case all files in /etc/courier/userdb are essentially concatenated, and are treated as a single file. Each line takes the following format:</p>
 <pre><i>name</i>&lt;TAB&gt;<i>field</i>=<i>value</i>|<i>field</i>=<i>value</i>...</pre> <p><i>name</i> is the account name. <i>name</i> MUST contain only lowercase characters If Courier is configured to treat lowercase and uppercase account names as identical, <i>name</i> is followed by exactly one tab character, then a list of field/value pairs separated by vertical slashes. <i>field</i> is the name of the field, <i>value</i> is the field value. Fields and values themself cannot contain slashes or control characters. Fields may be specified in any order. Here are all the currently defined fields. Note that not every field is used by every application that reads /etc/courier/userdb.dat.</p>
<p><i>uid</i> - <i>value</i> is a (possibly) unique numerical user ID for this account.</p>
<p><i>gid</i> - <i>value</i> is a (possibly) unique numerical group ID for this account.</p>
<p><i>home</i> - <i>value</i> is the account's home directory.</p>
<p><i>shell</i> - <i>value</i> is the account's default login shell.</p>
<p><i>systempw</i> - <i>value</i> is the account's password. See <b></b><b>userdbpw</b>(8)[1] for details on how to set up this field.</p>
<p><i>pop3pw, esmtppw, imappw...</i> - <i>value</i> specifies a separate password used only for authenticating access using a specific service, such as POP3, IMAP, or anything else. If not defined, <i>systempw</i> is always used. This allows access to an account to be restricted only to certain services, such as POP3, even if other services are also enabled on the server.</p>
<p><i>mail</i> - <i>value</i> specifies the location of the account's Maildir mailbox. This is an optional field that is normally used when <b>userdb</b> is used to provide aliases for other mail accounts. For example, one particular multi-domain E-mail service configuration that's used by both Qmail and Courier servers is to deliver mail for a mailbox in a virtual domain, such as &quot;user@example.com&quot;, to a local mailbox called &quot;example-user&quot;. Instead of requiring the E-mail account holder to log in as &quot;example-user&quot; to download mail from this account, a <b>userdb</b> entry for &quot;user@example.com&quot; is set up with <i>mail</i> set to the location of example-user's Maildir mailbox, thus hiding the internal mail configuration from the E-mail account holder's view.</p>
<p><i>quota</i> - <i>value</i> specifies the maildir quota for the account's Maildir. This has nothing to do with actual filesystem quotas. Courier has a software-based Maildir quota enforcement mechanism which requires additional setup and configuration. See <b></b><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)[2] for additional information.</p> <h3>/etc/courier/userdbshadow.dat</h3>
<p>All fields whose name ends with 'pw' will NOT copied to /etc/courier/userdb.dat. These fields will be copied to /etc/courier/userdbshadow.dat. <b>makeuserdb</b> creates /etc/courier/userdbshadow.dat without any group and world permissions. Note that <b>makeuserdb</b> reports an error if <b>/etc/courier/userdb</b> has any group or world permissions.</p> <h3>CONVERTING /etc/passwd and vpopmail to /etc/courier/userdb format</h3>
<p><b>pw2userdb</b> reads the /etc/passwd and /etc/shadow files and converts all entries to the /etc/courier/userdb format, printing the result on standard output. The output of <b>pw2userdb</b> can be saved as <b>/etc/courier/userdb</b> (or as some file in this subdirectory). Linear searches of /etc/passwd can be very slow when you have tens of thousands of accounts. Programs like <b>maildrop</b> always look in /etc/courier/userdb first. By saving the system password file in /etc/courier/userdb it is possible to significantly reduce the amount of time it takes to look up this information.</p>
<p>After saving the output of <b>pw2userdb</b>, you must still run <b>makeuserdb</b> to create /etc/courier/userdb.dat.</p>
<p><b>vchkpw2userdb</b> converts a vpopmail-style directory hierarchy to the /etc/courier/userdb format. This is an external virtual domain management package that's often used with Qmail servers.</p>
<p>Generally, an account named 'vpopmail' is reserved for this purpose. In that account the file users/vpasswd has the same layout as /etc/passwd, and performs a similar function, except that all userid in users/vpasswd have the same userid. Additionally, the domains subdirectory stores virtual accounts for multiple domains. For example, domains/example.com/vpasswd has the passwd file for the domain <i>example.com</i>. Some systems also have a soft link, <i>domains/default</i>, that points to a domain that's considered a &quot;default&quot; domain.</p>
<p>The <b>vchkpw2userdb</b> reads all this information, and tries to convert it into the /etc/courier/userdb format. The <i>--vpopmailhost</i> option specifies the top level directory, if it is not the home directory of the vpopmail account.</p>
<p>The <b>vchkpw2userdb</b> script prints the results on standard output. If specified, the <i>--todir</i> option tries to convert all vpasswd files one at a time, saving each one individually in <i>dir</i>. For example:</p>
 <pre>mkdir /etc/courier/userdb
vchkpw2userdb --todir=/etc/courier/userdb/vpopmail
makeuserdb</pre> <p>It is still necessary to run <b>makeuserdb</b>, of course, to create the binary database file /etc/courier/userdb.dat</p>
<p>NOTE: You are still required to create the <b>/etc/courier/userdb</b> entry which maps system userids back to accounts, &quot;<i>uid</i>=&lt;TAB&gt;<i>name</i>&quot;, if that's applicable. <b>vchkpw2userdb</b> will not do it for you.</p>
<p>NOTE: <b>makeuserdb</b> may complain about duplicate entries, if your &quot;default&quot; entries in users/vpasswd or domains/default/vpasswd are the same as anything in any other /etc/courier/userdb file. It is also likely that you'll end up with duplicate, but distinct, entries for every account in the default domain. For example, if your default domain is example.com, you'll end up with duplicate entries - you'll have entries for both <i>user</i> and <i>user@example.com</i>.</p>
<p>If you intend to maintain the master set of accounts using vchkpw/vpopmail, in order to avoid cleaning this up every time, you might want to consider doing the following: run <b>vchkpw2userdb</b> once, using the <i>--todir</i> option. Then, go into the resulting directory, and replace one of the redundant files with a soft link to /dev/null. This allows you to run <b>vchkpw2userdb</b> without having to go in and cleaning up again, afterwards.</p> <h2>/ETC/COURIER/USERDB SUBDIRECTORY</h2>
<p>/etc/courier/userdb can be a subdirectory instead of a text file. This has the effect of concatenating all files in that directory (subject to the following checks) and then using the result as the /etc/courier/userdb. The following checks are made:</p>

<p>•Files whose names contain a tilde, “~” are skipped over.</p>

<p>•Files whose names end with the following suffixes result in an error message: “.rpmsave”, “.rpmnew”, and “.dpkg-<i>suffix</i>”. These files are backup files created by package manager when updating to a newer version of the package and contain the old or the new version of a configuration file whose settings may be new or obsolete.</p><p>The contents of the file whose name does not have the suffix should be checked against the backup. The backup file should be deleted after making any needed manual changes to the configuration file.</p> 
<p>•Files whose names end with the “.dist” suffix is also treated as a configuration file backup or template, but with the following exception: the “.dist” file gets ignored and automatically skipped over, without any error message, if the suffix-less file exists and its modification time is more recent than the “.dist” file's modification time.</p><p>Otherwise an error message gets reported. Resolving the error message is done by either copying the “.dist” file or editing and saving the file without the suffix (resulting in a newer timestamp).</p> <h2>FILES</h2> <pre>/etc/courier/userdb
/etc/courier/userdb.dat
/etc/courier/userdbshadow.dat
/etc/courier/userdb.tmp - temporary file
/etc/courier/userdbshadow.tmp - temporary file</pre> <h2>BUGS</h2>
<p><b>makeuserdb</b> is a Perl script, and uses Perl's portable locking. Perl's documentation notes that certain combinations of locking options may not work with some networks.</p> <h2>SEE ALSO</h2>
<p><b></b><b>userdb</b>(8)[3], <b></b><b>maildrop</b>(8)[4], <b></b><b>courier</b>(8)[5], <b></b><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)[2].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd><b>userdbpw</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/userdbpw.html</p>
<dl> 
<dt> 2.</dt> 
<dd><b><a href="/docs/linux/man/7-maildirquota/">maildirquota</a></b>(7)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/maildirquota.html</p>
<dl> 
<dt> 3.</dt> 
<dd><b>userdb</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/userdb.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b>maildrop</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/maildrop.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b>courier</b>(8)</dd>
</dl>
<p>[set $man.base.url.for.relative.links]/courier.html</p>
