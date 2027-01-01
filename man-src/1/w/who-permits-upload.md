---
title: "who-permits-upload(1)"
name: "who-permits-upload"
section: "1"
letter: "w"
url: "/docs/linux/man/1-who-permits-upload/"
description: "who-permits-upload – look-up Debian Maintainer access control lists"
---

<p>who-permits-upload – look-up Debian Maintainer access control lists</p> <h2>SYNOPSIS</h2>
<pre><code>who-permits-upload [-h] [-s keyring] [-d dm_url] [-s search_type] query [query ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>who-permits-upload</b> looks up the given Debian Maintainer (DM) upload permissions from ftp-master.debian.org and parses them in a human readable way. The tool can search by DM name, sponsor (the person who granted the permission) and by package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dmfile=</b><i>dm_url</i>, <b>-d</b> <i>dm_url</i></dt> 
<dd>Retrieve the DM permission file from the supplied URL. When this option is not present, the default value <i>https://ftp-master.debian.org/dm.txt</i> is used.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Display a usage summary and exit.</dd> 
<dt><b>--keyring=</b><i>keyring</i>, <b>-s</b> <i>keyring</i></dt> 
<dd>Use the supplied OpenPGP keyrings to look-up OpenPGP fingerprints from the DM permission file. When not present, the default Debian Developer and Maintainer keyrings are used (<i>/usr/share/keyrings/debian-keyring.gpg</i> and <i>/usr/share/keyrings/debian-maintainers.gpg</i>, installed by the <i>debian-keyring</i> package). <p>Separate keyrings with a colon &quot;:&quot;.</p> </dd> 
<dt><b>--search=</b><i>search_type</i>, <b>-s</b> <i>search_type</i></dt> 
<dd>Modify the look-up behavior. This influences the interpretation of the <i>query</i> argument. Supported search types are:</dd>
</dl> <dl> 
<dt><b>package</b></dt> 
<dd>Search for a source package name. This is also the default when <b>--search</b> is omitted. Since package names are unique, this will return given ACLs - if any - for a single package.</dd> 
<dt><b>uid</b></dt> 
<dd>Search for a Debian Maintainer. This should be (a fraction of) a name. It will return all ACLs assigned to matching maintainers.</dd> 
<dt><b>sponsor</b></dt> 
<dd>Search for a sponsor (i.e. a Debian Developer) who granted DM permissions. This will return all ACLs given by the supplied developer. <p>Note that this is an expensive operation which may take some time.</p> </dd>
</dl> 
<dl> 
<dt><i>query</i></dt> 
<dd>A case sensitive argument to be looked up in the ACL permission file. The exact interpretation of this argument is dependent by the <b>--search</b> argument. <p>This argument can be repeated.</p> </dd>
</dl> <h2>EXIT VALUE</h2>
<dl> 
<dt>0</dt> 
<dd>Success</dd> 
<dt>1</dt> 
<dd>An error occurred</dd> 
<dt>2</dt> 
<dd>The command line was not understood</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>who-permits-upload --search=sponsor arno@debian.org</dt> 
<dd>Search for all DM upload permissions given by the UID &quot;arno@debian.org&quot;. Note, that only primary UIDs will match.</dd> 
<dt>who-permits-upload -s=sponsor &quot;Arno Töll&quot;</dt> 
<dd>Same as above, but use a full name instead.</dd> 
<dt>who-permits-upload apache2</dt> 
<dd>Look up who gave upload permissions for the apache2 source package.</dd> 
<dt>who-permits-upload --search=uid &quot;Paul Tagliamonte&quot;</dt> 
<dd>Look up all DM upload permissions given to &quot;Paul Tagliamonte&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>who-permits-upload</b> was written by Arno Töll &lt;arno@debian.org&gt; and is licensed under the terms of the General Public License (GPL) version 2 or later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b>who-uploads</b>(1)</p>
<p><i>https://lists.debian.org/debian-devel-announce/2012/09/msg00008.html</i></p>
