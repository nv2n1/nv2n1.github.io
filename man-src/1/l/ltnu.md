---
title: "ltnu(1)"
name: "ltnu"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltnu/"
description: "ltnu – lists packages of a maintainer ordered by last upload"
---

<p>ltnu – lists packages of a maintainer ordered by last upload</p> <h2>SYNOPSIS</h2>
<p>env DEBEMAIL=maintainer ltnu [-m]</p><p>ltnu [-m] maintainer</p><p>ltnu --help</p><h2>DESCRIPTION</h2>
<p><b>ltnu</b> (Long Time No Upload) queries the public mirror of the Ultimate Debian Database (udd-mirror.debian.net) for all uploads of packages by the given uploader or maintainer and displays them ordered by the last upload of that package to Debian Unstable, oldest uploads first.</p>
<p>Its primary purpose is to check which of your own or your team's packages haven't been uploaded for a long time and likely need a packaging revamp. It's less suitable for MIA team purposes as it doesn't make a difference with regards to who actually uploaded a package.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-m</dt> 
<dd>Only search in the Maintainer field and ignore the Uploaders field.</dd>
</dl> <h2>PARAMETERS</h2>
<p>The maintainer/uploader to query can be given either by setting $DEBEMAIL as environment variable or as single commandline parameter.</p>
<p>If a commandline parameter does not contain an &quot;@&quot;, &quot;@debian.org&quot; is appended, e.g. &quot;ltnu abe&quot; queries for &quot;abe@debian.org&quot;.</p>
<p>Exceptions are some shortcuts for common, long e-mail addresses. So far implemented shortcuts:</p>
<dl> 
<dt>pkg-gnustep</dt> 
<dd>pkg-gnustep-maintainers@lists.alioth.debian.org</dd> 
<dt>pkg-perl</dt> 
<dd>pkg-perl-maintainers@lists.alioth.debian.org</dd> 
<dt>pkg-zsh</dt> 
<dd>pkg-zsh-devel@lists.alioth.debian.org</dd> 
<dt>qa</dt> 
<dd>packages@qa.debian.org</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are honoured:</p>
<dl> 
<dt>DEBEMAIL</dt> 
<dd>Used for querying if no parameter is given.</dd> 
<dt>PAGER</dt> 
<dd>Used by <b>psql</b> as pager.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    $ ltnu pkg-zsh
             source          |     ver      |        uploaded
    -------------------------+--------------+------------------------
     zgen                    | 0~20150919-3 | 2016-08-24 04:55:31+00
     zplug                   | 2.4.1-1      | 2017-01-13 09:51:26+00
     zsh-syntax-highlighting | 0.6.0-1      | 2017-08-30 09:06:26+00
     zsh                     | 5.4.2-2      | 2017-11-02 20:56:55+00
    (4 rows)
</pre> <h2>DEPENDENCIES</h2>
<p><b>ltnu</b> uses the PostgreSQL client command <b>psql</b> and hence needs Debian's <b>postgresql-client</b> package to be installed.</p> <h2>AUTHOR, COPYRIGHT, LICENSE</h2>
<p>Copyright 2017 Axel Beckert &lt;abe@debian.org&gt;. Licensed under the GNU General Public License, version 2 or later.</p> <h2>SEE ALSO</h2>
<p>&lt;https://udd-mirror.debian.net/&gt;, &lt;https://udd.debian.org/&gt;, &lt;https://wiki.debian.org/UltimateDebianDatabase&gt;</p>
