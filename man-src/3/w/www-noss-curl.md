---
title: "WWW::Noss::Curl(3)"
name: "www-noss-curl"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-noss-curl/"
description: "WWW::Noss::Curl – Interface to curl command"
---

<p>WWW::Noss::Curl – Interface to curl command</p> <h2>USAGE</h2>
<pre>  use WWW::Noss::Curl qw(curl);
  curl('https://url', 'output');
</pre> <h2>DESCRIPTION</h2>
<p><b>WWW::Noss::Curl</b> is a module that provides an interface to the <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) command for fetching network resources. This is a private module, please consult the noss manual for user documentation.</p> <h2>SUBROUTINES</h2>
<p>Subroutines are not automatically exported.</p>
<dl> 
<dt>$rt = curl($link, $output, [ %param ])</dt> 
<dd><b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) $link and download it to $output. %param is an optional hash argument of additional parameters to pass. <p>Returns the exit code of <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1). A return value of 0 means success, non-zero means failure. curl_error() can be used to describe the return value.</p> <p>The following are valid fields for the %param hash:</p> </dd>
</dl> <dl> 
<dt>verbose</dt> 
<dd>Boolean determining whether to enable verbose output or not. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--silent&quot; option. Defaults to false.</dd> 
<dt>agent</dt> 
<dd>String to use as user agent. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--user-agent&quot; option. Defaults to none.</dd> 
<dt>time_cond</dt> 
<dd>Only download a file if it has been modified past the given time. Can either be a timestamp or file. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--time-cond&quot; option. Defaults to none.</dd> 
<dt>remote_time</dt> 
<dd>Copy the remote file's modification time when downloading a file. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--remote-time&quot; option. Defaults to false.</dd> 
<dt>etag_save</dt> 
<dd>Path to file to write remote file's etag to, if it has one. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--etag-save&quot; option. Defaults to none.</dd> 
<dt>etag_compare</dt> 
<dd>Path to file to compare remote file's etag to, only downloading the remote file if the etags differ. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--etag-compare&quot; option. Defaults to none.</dd> 
<dt>limit_rate</dt> 
<dd>Download rate to limit <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) to. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--limit-rate&quot; option. Defaults to none.</dd> 
<dt>user_agent</dt> 
<dd>User agent string to send to server. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--user-agent&quot; option. Defaults to none.</dd> 
<dt>timeout</dt> 
<dd>Maximum time in seconds a transfer is allowed to take. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--max-time&quot; option. Defaults to no timeout.</dd> 
<dt>fail</dt> 
<dd>Boolean determining if <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) should fail with no output on server errors. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--fail&quot; option. Defaults to false.</dd> 
<dt>proxy</dt> 
<dd>Host to use as proxy. Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--proxy&quot; option. Defaults to none.</dd> 
<dt>proxy_user</dt> 
<dd>Username and password to use for proxy, seperated by a colon (&quot;user:pwd&quot;). Corresponds to <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1)'s &quot;--proxy-user&quot; option. Defaults to none.</dd>
</dl> 
<dl> 
<dt>$desc = curl_error($rt)</dt> 
<dd>Returns the string description of the curl() exit code $rt.</dd>
</dl> <h2>GLOBAL VARIABLES</h2>
<dl> 
<dt>%WWW::Noss::Curl::CODES</dt> 
<dd>Hash of curl() exit codes and their corresponding string descriptions. Use of the curl_error() function is preferable.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Samuel Young, &lt;samyoung12788@gmail.com&gt;.</p>
<p>This project's source can be found on its Codeberg page &lt;https://codeberg.org/1-1sam/noss.git&gt;. Comments and pull requests are welcome!</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2025 Samuel Young</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-curl/">curl</a></b>(1), noss</p>
