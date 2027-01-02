---
title: "checksendmail(8)"
name: "checksendmail"
section: "8"
letter: "c"
url: "/docs/linux/man/8-checksendmail/"
description: "checksendmail – verify sendmail address transformations."
---

<p><code>checksendmail</code> – verify sendmail address transformations.</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>checksendmail</code></td> <td>[<code>-a</code>] [<code>-d</code>] [<code>-b</code>] [<code>-C</code> <var>file.cf</var>] [<code>-b</code> <var>sendmail_binary</var>] [<code>-l</code> <var>log_file</var>] [<code>-r</code> <var>resolve</var>] [<code>-T</code> <var>test.address</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>checksendmail</code> program is a perl script that aids the testing of sendmail(8)'s various configuration files. <code>checksendmail</code> passes typical addresses (supplied in input files) through sendmail and prints the results of the resolution and transformation routines.</p>
<p>The input files contain a list of addresses, one per line. For example:</p> <pre>user
user@site
user@site.com</pre> <p>The input file can contain comments started with a <i>#</i> and blank lines.</p> <h2>OPTIONS</h2> <dl> 
<dt><code>-a</code></dt> 
<dd>Show aliasing of local addresses in mail address resolution phase of testing</dd> 
<dt><code>-d</code></dt> 
<dd>Precede each address translation line with ruleset sequence summary</dd> 
<dt><code>-C</code> <var>file.cf</var></dt> 
<dd>Use the sendmail configuration file <var>file.cf</var> instead of the default /etc/sendmail.cf file.</dd> 
<dt><code>-b</code> <var>sendmail_binary</var></dt> 
<dd>Use the specified <var>sendmail_binary</var> as the path to invoke sendmail (instead of /usr/sbin/sendmail).</dd> 
<dt><code>-l</code> <var>log_file</var></dt> 
<dd>Log sendmail address test mode debugging output to <var>log_file</var></dd> 
<dt><code>-r</code> <var>resolve</var></dt> 
<dd>Use <var>resolve</var> as the input file for the addresses to be used for mail resolving. Defaults to <var>address.resolve</var>.</dd> 
<dt><code>-T</code> <var>test.address</var></dt> 
<dd>Use <var>test.address</var> as the single address to test. Cannot be used in conjunction with file setting flags.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following command will pass the addresses in <var>address.resolve</var> through sendmail using the configuration information in <var>myconfig.cf</var>.</p> <pre>example% cat address.resolve
user
user@site
user@site.com

example% checksendmail -C myconfig.cf
system: myhost.gadget.com		current dir: /tmp/Checksendmail
resolve file: address.resolve
sendmail binary: /usr/sbin/sendmail	sendmail version: 8.9.3
config file: /etc/sendmail.cf		config file version: V8/Berkeley

Mail address resolution
user                        --(ether )--&gt;  user[rmtc]
user@site                   --(ether )--&gt;  user@site[rmtc]
user@site.com               --(ether )--&gt;  user@site.com[rmtc]

`To' address transformations for mailer ether:
user                        ----&gt;  user
user@site                   ----&gt;  user@site
user@site.com               ----&gt;  user@site.com

`From' address transformations for mailer ether:
user                        ----&gt;  user
user@site                   ----&gt;  user
user@site.com               ----&gt;  user</pre> <p>The first section of the output shows how the addresses in the input files are resolved by sendmail(8). Consider the following output line:</p>

<p><code>user@site.com	--(ether )--&gt; user@site.com[rmtc]</code></p>
<p>The input address <i>user@site.com</i> resolves to use the <i>ether</i> mailer. That mailer is directed to send the mail to to the user <i>user@site.com</i> at site <i>rmtc</i> (as indicated in the square brackets).</p>
<p>The two later sections of output show how the addresses specified as the <i>To</i> and <i>From</i> address are transformed in the text of the headers. In the example above, the <i>To</i> addresses are untouched. The <i>From</i> addresses, however, all lose their machine information on the way through the mailer:</p>

<p><code>user@site		----&gt; user</code></p>
<p>This may be desirable when using a configuration file on a workstation which is to be hidden as a mailhost from the rest of the network.</p>
<p>The following is a set of addresses used at one site for the purposes of testing address resolution. Comments after the addresses detail why particular addresses are present:</p> <dl> 
<dt>user</dt> 
<dd>Standard trivial address</dd> 
<dt>user@rmtc</dt> 
<dd>qualified at one level</dd> 
<dt>user@rmtc.central</dt> 
<dd>qualified at two levels</dd> 
<dt>user@rmtc.central.sun.com</dt> 
<dd>qualified all the way</dd> 
<dt>rmtc!user</dt> 
<dd>local but specified as uucp</dd> 
<dt>user@summit</dt> 
<dd>a workstation (normally delivered locally, though)</dd> 
<dt>user@summit.central</dt> 
<dd>same but more qualified</dd> 
<dt>user@summit.central.sun.com</dt> 
<dd>same but fully qualified</dd> 
<dt>summit!user</dt> 
<dd>same but specified as uucp</dd> 
<dt>user@prisma</dt> 
<dd>Backward compatibility tests</dd> 
<dt>user@prisma.com</dt> <dd style="width: auto;"> </dd> 
<dt>prisma!user</dt> <dd style="width: auto;"> </dd> 
<dt>user@central</dt> 
<dd>Superior domain testing</dd> 
<dt>user@machine.central</dt> 
<dd>more qualified, but unknown</dd> 
<dt>user@summit.central</dt> 
<dd>more qualified and known</dd> 
<dt>user@eng</dt> 
<dd>name in faraway domain</dd> 
<dt>user@machine.eng</dt> 
<dd>unknown machine in faraway domain</dd> 
<dt>user@summit.eng</dt> 
<dd>local machine, far away domain</dd> 
<dt>user@hoback</dt> 
<dd>far away machine</dd> 
<dt>user@machine</dt> 
<dd>apparently local but unknown machine</dd> 
<dt>user@sun.com</dt> 
<dd>Standard trivial address</dd> 
<dt>user@machine.dom.sun.com</dt> 
<dd>fully qualified but unknown machine</dd> 
<dt>user@foo.com</dt> 
<dd>standard, known, really far away domain</dd> 
<dt>user@foo.dom</dt> 
<dd>standard, unknown, really far away domain</dd> 
<dt>site!user</dt> 
<dd>Single level uucp</dd> 
<dt>site1!site2!user</dt> 
<dd>Double level uucp</dd> 
<dt>user@foo.dom@bar.dom</dt> 
<dd>Trickier address</dd> 
<dt>site!user@foo.dom</dt> 
<dd>Mixed uucp/domain</dd> 
<dt>site!user@uunet.uu.net</dt> 
<dd>Mixed double uucp/domain</dd>
</dl> <h2>NOTES</h2>
<p>Note that <code>checksendmail</code> is a perl script. If your site does not have <a href="/docs/linux/man/1-perl/">perl</a>(1), it can be obtained via anonymous ftp from <i>ftp.uu.net</i>.</p>
<p>sendmail requires that the user have access to directory specified by the <i>OQ</i> parameter in the configuration file (normally /usr/spool/mqueue). <code>checksendmail</code> verifies that the user has access to this directory before allowing the test to continue.</p> <h2>AUTHORS</h2> <pre>Gene Kim
Rob Kolstad
Jeff Polk</pre> <p>Modified by Robert Harker</p> <h2>SEE ALSO</h2>
<p>sendmail(8)</p>
