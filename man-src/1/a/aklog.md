---
title: "aklog(1)"
name: "aklog"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aklog/"
description: "aklog – Obtain tokens for authentication to AFS"
---

<p>aklog – Obtain tokens for authentication to AFS</p> <h2>SYNOPSIS</h2>
<p>aklog [-d] [-hosts] [-zsubs] [-noprdb] [-noauth] [-linked] [-force] [-524] [-setpag] [-insecure_des] [[-cell | -c] &lt;cell&gt; [-k &lt;Kerberos realm&gt;]]+</p><p>aklog [-d] [-hosts] [-zsubs] [-noprdb] [-noauth] [-linked] [-force] [-524] [-setpag] [-insecure_des] [-path | -p] &lt;path&gt;+</p><h2>DESCRIPTION</h2>
<p>The <b>aklog</b> program authenticates to a cell in AFS by obtaining AFS tokens using a Kerberos 5 ticket. If <b>aklog</b> is invoked with no command-line arguments, it will obtain tokens for the workstation's local cell. It may be invoked with an arbitrary number of cells and pathnames to obtain tokens for multiple cells. <b>aklog</b> knows how to expand cell name abbreviations, so cells can be referred to by enough letters to make the cell name unique among the cells the workstation knows about.</p>
<p><b>aklog</b> obtains tokens by obtaining a Kerberos service ticket for the AFS service and then storing it as a token. By default, it obtains that ticket from the realm corresponding to that cell (the uppercase version of the cell name), but a different realm for a particular cell can be specified with <b>-k</b>. <b>-k</b> cannot be used in <b>-path</b> mode (see below).</p>
<p>When a Kerberos 5 cross-realm trust is used, <b>aklog</b> looks up the AFS ID corresponding to the name (Kerberos principal) of the person invoking the command, and if the user doesn't exist and the &quot;system:authuser@FOREIGN.REALM&quot; PTS group exists, then it attempts automatic registration of the user with the foreign cell. The user is then added to the &quot;system:authuser@FOREIGN.REALM&quot; PTS group if registration is successful. Automatic registration in the foreign cell will fail if the group quota for the &quot;system:authuser@FOREIGN.REALM&quot; group is less than one. Each automatic registration decrements the group quota by one.</p> <h2>CAUTIONS</h2>
<p>When using <b>aklog</b>, be aware that AFS uses the Kerberos v4 principal naming format, not the Kerberos v5 format, when referring to principals in PTS ACLs, <i>UserList</i>, and similar locations. AFS will internally map Kerberos v5 principal names to the Kerberos v4 syntax by removing any portion of the instance after the first period (generally the domain name of a host principal), changing any &quot;/&quot; to &quot;.&quot;, and changing an initial principal part of &quot;host&quot; to &quot;rcmd&quot;. In other words, to create a PTS entry for the Kerberos v5 principal &quot;user/admin&quot;, refer to it as &quot;user.admin&quot;, and for the principal &quot;host/shell.example.com&quot;, refer to it as &quot;rcmd.shell&quot;.</p>
<p>The <b>aklog</b> mapping of Kerberos v5 principal to Kerberos v4 principal and the determination that a Kerberos realm is foreign is performed in the absence of the actual AFS server configuration. If the <b>aklog</b> mapping of Kerberos v5 principal to Kerberos v4 principal or the foreign realm determination is wrong, the PTS name-to-id lookup will produce the wrong AFS ID for the user. The AFS ID is only used for display purposes and should not be trusted. Use the <b>-noprdb</b> switch to disable the PTS name-to-id lookup.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-524</b></dt> 
<dd>Normally, <b>aklog</b> generates native K5 tokens. This flag tells <b>aklog</b> to instead use the krb524 translation service to generate K4 or rxkad2b tokens, which may be necessary for AFS cells that don't support native K5 tokens. Support for native K5 tokens were added in OpenAFS 1.2.8.</dd> 
<dt><b>-cell</b> &lt;<i>cell</i>&gt;, <b>-c</b> &lt;<i>cell</i>&gt;</dt> 
<dd>This flag tells <b>aklog</b> that the next argument is the name of a cell to authenticate to. It normally isn't necessary; <b>aklog</b> normally determines whether an argument is a cell or a path name based on whether it contains &quot;/&quot; or is &quot;.&quot; or &quot;..&quot;. The cell may be followed by <b>-k</b> to specify the corresponding Kerberos realm.</dd> 
<dt><b>-d</b></dt> 
<dd>Turns on printing of debugging information. This option is not intended for general users.</dd> 
<dt><b>-force</b></dt> 
<dd>Normally, aklog will not replace tokens with new tokens that appear to be identical. If this flag is given, it will skip that check.</dd> 
<dt><b>-hosts</b></dt> 
<dd>Prints all the server addresses which may act as a single point of failure in accessing the specified directory path. Each element of the path is examined, and as new volumes are traversed, if they are not replicated, the server's IP address containing the volume will be displayed. The output is of the form:  <pre>    host: &lt;ip-address&gt;
    </pre> <p>This option is only useful in combination with paths as arguments rather than cells.</p> </dd> 
<dt><b>-k</b> &lt;<i>Kerberos realm</i>&gt;</dt> 
<dd>This flag is valid only immediately after the name of the cell. It tells <b>aklog</b> to use that Kerberos realm when authenticating to the preceding cell. By default, <b>aklog</b> will use the realm (per the local Kerberos configuration) of the first database server in the cell, so this flag normally won't be necessary.</dd> 
<dt><b>-linked</b></dt> 
<dd>If the AFS cell is linked to another AFS cell, get tokens for both. <p>-item <b>-insecure_des</b></p> <p>Configure libkrb5 to allow the use of the (insecure) single-DES encryption types. When rxkad-k5 is in use, this is not needed.</p> </dd> 
<dt><b>-noauth</b></dt> 
<dd>Don't actually authenticate, just do everything else <b>aklog</b> does up to setting tokens.</dd> 
<dt><b>-noprdb</b></dt> 
<dd>Ordinarily, <b>aklog</b> looks up the AFS ID corresponding to the name of the person invoking the command, and if the user doesn't exist, the cell is a foreign one, the system:authuser@FOREIGN.REALM PTS group exists, and has a positive group quota, then it attempts automatic registration of the user with the foreign cell. Specifying this flag turns off this functionality. This may be desirable if the protection database is unavailable for some reason and tokens are desired anyway, or if one wants to disable user registration.</dd> 
<dt><b>-path</b> &lt;<i>pathname</i>&gt;, <b>-p</b> &lt;<i>pathname</i>&gt;</dt> 
<dd>This flag tells <b>aklog</b> that the next argument is a path in AFS. <b>aklog</b> will walk that path and obtain tokens for every cell needed to access all of the directories. Normally, this flag isn't necessary; <b>aklog</b> assumes an argument is a path if it contains &quot;/&quot; or is &quot;.&quot; or &quot;..&quot;.</dd> 
<dt><b>-setpag</b></dt> 
<dd>When setting tokens, attempt to put the parent process in a new PAG. This is usually used as part of the login process but can be used any time to create a new AFS authentication context. Note that this in some cases relies on dangerous and tricky manipulations of kernel records and will not work on all platforms or with all Linux kernels.</dd> 
<dt><b>-zsubs</b></dt> 
<dd>Prints out the Zephyr subscription information to get alerts regarding all of the file servers required to access a particular path. The output is of the form:  <pre>    zsub: &lt;instance&gt;
    </pre> <p>where &lt;instance&gt; is the instance of a class &quot;filsrv&quot; Zephyr subscription.</p> </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>KRB5CCNAME</dt> 
<dd>As with most programs that use an existing Kerberos ticket cache, <b>aklog</b> can be told to use a cache other than the default by setting the environment variable KRB5CCNAME. On UNIX and Linux systems, this variable is normally set to a file name, but may point to other types of caches. See the documentation of your Kerberos implementation for more details.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.xlog</i></dt> 
<dd>If this file exists in the user's home directory, it should contain a list of AFS cells to which to authenticate, one per line. If <b>aklog</b> is invoked without any options, it will attempt to obtain tokens in every cell listed in this file if it exists, rather than only obtaining tokens for the local cell.</dd>
</dl> <h2>EXIT CODES</h2>
<p>The exit status of <b>aklog</b> will be one of the following:</p>
<dl> 
<dt>0</dt> 
<dd>Success -- No error occurred.</dd> 
<dt>1</dt> 
<dd>Usage -- Bad command syntax; accompanied by a usage message.</dd> 
<dt>2</dt> 
<dd>Something failed -- More than one cell or pathname was given on the command line and at least one failure occurred. A more specific error status is returned when only one directive is given.</dd> 
<dt>3</dt> 
<dd>AFS -- Unable to get AFS configuration or unable to get information about a specific cell.</dd> 
<dt>4</dt> 
<dd>Kerberos -- Unable to get tickets for authentication.</dd> 
<dt>5</dt> 
<dd>Token -- Unable to get tokens.</dd> 
<dt>6</dt> 
<dd>Bad pathname -- The path given was not a directory or <b><a href="/docs/linux/man/2-lstat/">lstat</a></b>(2) failed on some component of the pathname.</dd> 
<dt>7</dt> 
<dd>Miscellaneous -- An internal failure occurred. For example, <b>aklog</b> returns this if it runs out of memory.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To get tokens for the local cell:</p>

<pre>    % aklog
</pre>
<p>To get tokens for the &quot;prod.example.org&quot; cell:</p>

<pre>    % aklog prod.example.org
</pre>
<p>or</p>

<pre>    % aklog prod
</pre>
<p>The latter will work if you local cache manager already knows about the &quot;prod&quot; cell.</p>
<p>To get tokens adequate to read <i>/afs/prod.example.org/user/p/potato</i>:</p>

<pre>    % aklog /afs/prod.example.org/user/p/potato
</pre>
<p>To get tokens for &quot;testcell.example.org&quot; that is in a test Kerberos realm:</p>

<pre>    % aklog testcell.example.org -k TESTREALM.EXAMPLE.ORG
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kinit/">kinit</a></b>(1), <b>tokens</b>(1), <b>unlog</b>(1)</p> <h2>AUTHOR</h2>
<p>Manpage originally written by Emanuel Jay Berkenbilt (MIT-Project Athena). Extensively modified by Russ Allbery &lt;rra@stanford.edu&gt;.</p> <h2>COPYRIGHT</h2>
<p>Original manpage is copyright 1990, 1991 Massachusetts Institute of Technology. All rights reserved.</p>
<p>Copyright 2006 Russ Allbery &lt;rra@stanford.edu&gt;.</p>
<p>Export of this software from the United States of America may require a specific license from the United States Government. It is the responsibility of any person or organization contemplating export to obtain such a license before exporting.</p>
<p>WITHIN THAT CONSTRAINT, permission to use, copy, modify, and distribute this software and its documentation for any purpose and without fee is hereby granted, provided that the above copyright notice appear in all copies and that both that copyright notice and this permission notice appear in supporting documentation, and that the name of M.I.T. not be used in advertising or publicity pertaining to distribution of the software without specific, written prior permission. Furthermore if you modify this software you must label your software as modified software and not distribute it in such a fashion that it might be confused with the original MIT software. M.I.T. makes no representations about the suitability of this software for any purpose. It is provided &quot;as is&quot; without express or implied warranty.</p>
<p>THIS SOFTWARE IS PROVIDED ``AS IS'' AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
