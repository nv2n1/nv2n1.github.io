---
title: "Config::Model::models::Approx(3)"
name: "config-model-models-approx"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-approx/"
description: "Config::Model::models::Approx – Configuration class Approx"
---

<p>Config::Model::models::Approx – Configuration class Approx</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p>
<p>Configuration model for Approx</p> <h2>Elements</h2> <h3>cache - approx cache directory</h3>
<p>Specifies the location of the approx cache directory (default: /var/cache/approx). It and all its subdirectories must be owned by the approx server (see also the $user and $group parameters, below.) <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>/var/cache/approx</dd>
</dl> <h3>interval - file cache expiration in minutes</h3>
<p>Specifies the time in minutes after which a cached file will be considered too old to deliver without first checking with the remote repository for a newer version. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>720</dd>
</dl> <h3>max_rate - maximum download rate from remote repositories</h3>
<p>Specifies the maximum download rate from remote repositories, in bytes per second (default: unlimited). The value may be suffixed with &quot;K&quot;, &quot;M&quot;, or &quot;G&quot; to indicate kilobytes, megabytes, or gigabytes per second, respectively. <i> Optional. Type uniline. </i></p> <h3>max_redirects - maximum number of HTTP redirections</h3>
<p>Specifies the maximum number of HTTP redirections that will be followed when downloading a remote file. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>5</dd>
</dl> <h3>user - user that owns the files in the approx cache</h3>
<p><i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>approx</dd>
</dl> <h3>group - group that owns the files in the approx cache</h3>
<p><i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>approx</dd>
</dl> <h3>syslog - <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) facility to use when logging</h3>
<p><i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>daemon</dd>
</dl> <h3>pdiffs - support IndexFile diffs</h3>
<p><i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>1</dd>
</dl> <h3>offline - use cached files when offline</h3>
<p>Specifies whether to deliver (possibly out-of-date) cached files when they cannot be downloaded from remote repositories. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>max_wait - max wait for concurrent file download</h3>
<p>Specifies how many seconds an <b>approx</b>(8) process will wait for a concurrent download of a file to complete, before attempting to download the file itself. <i> Optional. Type integer. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>10</dd>
</dl> <h3>verbose</h3>
<p>Specifies whether informational messages should be printed in the log. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>debug</h3>
<p>Specifies whether debug messages should be printed in the log. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>distributions - remote repositories</h3>
<p>The other name/value pairs are used to map distribution names to remote repositories. For example,</p>

<pre>  debian     =&gt;   http://ftp.debian.org/debian
  security   =&gt;   http://security.debian.org/debian-security
</pre>
<p>Use the distribution name as the key of the hash element and the URL as the value . <i> Optional. Type hash of uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2011, Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL-2.1+</dt> 

</dl>
