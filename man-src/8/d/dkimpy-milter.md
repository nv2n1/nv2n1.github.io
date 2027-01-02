---
title: "dkimpy-milter(8)"
name: "dkimpy-milter"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dkimpy-milter/"
description: "dkimpy – DKIM signing and verifying filter for MTAs"
---

<p><b>dkimpy</b> - DKIM signing and verifying filter for MTAs</p> <h2>SYNOPSIS</h2>
<pre><code>dkimpy-milter [configfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>dkimpy-milter</b> implements the <b>DKIM</b> standard for signing and verifying e-mail messages on a per-domain basis.</p>
<p><b>dkimpy-milter</b> uses the <i>milter</i> interface, originally distributed as part of version 8.11 of <b>sendmail(8),</b> to provide DKIM signing and/or verifying service for mail transiting a milter-aware MTA.</p>
 <h2>DATA SETS</h2>
<p>Many of the configuration file parameters will refer to a &quot;dataset&quot; as their values. This refers to a string that either contains the list of desirable values, or to a file that contains them, or a database containing the data.</p>
<p>Some data sets require that the value contain more than one entry. How this is done depends on which data set type is used. Not all these datasets are currently used by dkimpy-milter. See <b>dkimpy-milter.conf(5)</b> for details about specific options and which dataset types they use.</p>
<p>In particular:</p>
<dl> 
<dt><i>a)</i></dt> 
<dd>If the string begins with &quot;file:&quot;, then the remainder of the string is presumed to refer to a flat file that contains elements of the data set, one per line. If a line contains whitespace-separated values, then the line is presumed to define a key and its corresponding value. Blank lines are ignored, and the hash (&quot;#&quot;) character denotes the start of a comment. If a value contains multiple entries, the entries should be separated by colons.</dd> 
<dt><i>b)</i></dt> 
<dd>If the string begins with &quot;refile:&quot;, then the remainder of the string is presumed to specify a file that contains a set of patterns, one per line, and their associated values. The pattern is taken as the start of the line to the first whitespace, and the portion after that whitespace is taken as the value to be used when that pattern is matched. Patterns are simple wildcard patterns, matching all text except that the asterisk (&quot;*&quot;) character is considered a wildcard. If a value contains multiple entries, the entries should be separated by colons.</dd> 
<dt><i>i)</i></dt> 
<dd>If the string contains none of these prefixes but starts with a slash (&quot;/&quot;) character, or &quot;./&quot; or &quot;../&quot;, it is presumed to be a flat file as described above. Note: In OpenDKIM &quot;./&quot; and &quot;../&quot; only apply to KeyTable, but for dkimpy-milter it is generally applicable and KeyTable specification is not a special case.</dd> 
<dt><i>j)</i></dt> 
<dd>If the string begins with &quot;csl:&quot;, the string is treated as a comma-separated list as described in m) below.</dd> 
<dt><i>l)</i></dt> 
<dd>If the string begins with &quot;mdb:&quot;, it refers to a directory that contains a memory database, as provided by libmdb from OpenLDAP. [Not implemented yet]</dd> 
<dt><i>m)</i></dt> 
<dd>In any other case, the string is presumed to be a comma-separated list. Elements in the list are either simple data elements that are part of the set or, in the case of an entry of the form &quot;x=y&quot;, are stored as key-value pairs as described above.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>See</dt> 
<dd><i>dkimpy-milter.conf (5)</i> for information about available options. Unlike OpenDKIM, with the exception of -P for the pidfile and specifying the configuration file to use, dkimpy-milter does not support command line option switches. <p>When signing a message, a <i>DKIM-Signature:</i> header will be prepended to the message. The signature is computed using the private key provided. You must be running a version of <i>sendmail(8)</i> recent enough to be able to do header prepend operations (8.13.0 or later).</p> <p>When verifying a message, an <i>Authentication-Results:</i> header will be prepended to indicate the presence of a signature and whether or not it could be validated against the body of the message using the public key advertised by the sender's nameserver. The value of this header can be used by mail user agents to sort or discard messages that were not signed or could not be verified.</p>  </dd>
</dl> <h2>FILE PERMISSIONS</h2>
<p>When the filter is started as the superuser and the UserID setting is used, the filter gives up its root privileges by changing to the specified user after the following steps are taken: (1) the configuration file (if any) is loaded; (2) if the KeyFile or KeyFileEd25519 settings are used, the keys are loaded into memory; (3) all data sets in the configuration file are opened, and those that are based on flat files are also read into memory; and (4) if ChangeRootDirectory is set, the process root is changed to that directory. This means on configuration reload, the filter will not be accessing these files or the configuration file as the superuser (and possibly from a different root), and any key files referenced by the KeyTable will also be accessed by the new user.</p>
<p>Thus, keys referenced by the KeyTable must always be accessible for read by the unprivileged user. Also, run-time reloads are not possible if any of the other files will not be readable by the unprivileged user.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variable(s) can be used to adjust the behaviour of this filter:</p>
<dl> 
<dt><i>DKIM_TMPDIR</i></dt> 
<dd>The directory to use when creating temporary files. The default is <i>/tmp.</i></dd>
</dl> <h2>NOTES</h2>
<p>When using DNS timeouts be sure not to use a timeout that is larger than the timeout being used for interaction between <i>sendmail</i> and the filter. Otherwise, the MTA could abort a message while waiting for a reply from the filter, which in turn is still waiting for a DNS reply.</p>
<p>Features that involve specification of IPv4 addresses or CIDR blocks will use the <i><a href="/docs/linux/man/3-inet_addr/">inet_addr</a>(3)</i> function to parse that information. Users should be familiar with the way that function handles the non-trivial cases (for example, &quot;192.0.2/24&quot; and &quot;192.0.2.0/24&quot; are not the same thing).</p> <h2>EXIT STATUS</h2>
<p>Filter exit status codes are selected according to <i>sysexits(3).</i></p> <h2>HISTORY</h2>
<p>DKIM is an amalgam of Yahoo!'s <b>DomainKeys</b> proposal, and Cisco's <b>Internet Identified Mail</b> (IIM) proposal.</p> <h2>VERSION</h2>
<p>This man page covers version 1.1.0 of <i>dkimpy-milter.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2008, Sendmail, Inc. and its suppliers. All rights reserved.</p>
<p>Copyright (c) 2009-2013, 2015, The Trusted Domain Project. All rights reserved.</p>
<p>Copyright (c) 2018, 2019 Scott Kitterman &lt;scott@kitterman.com&gt;</p> <h2>SEE ALSO</h2>
<p><i>dkimpy-milter.conf(5), sendmail(8)</i></p>
<p>Sendmail Operations Guide</p>
<p>RFC5321 - Simple Mail Transfer Protocol</p>
<p>RFC5322 - Internet Messages</p>
<p>RFC6376 - DomainKeys Identified Mail</p>
<p>RFC7601 - Message Header Field for Indicating Message Authentication Status</p>
<p>RFC8301 - Cryptographic Algorithm and Key Usage Update to DomainKeys Identified Mail (DKIM)</p>
<p>RFC8463 - A New Cryptographic Signature Method for DomainKeys Identified Mail (DKIM)</p>
