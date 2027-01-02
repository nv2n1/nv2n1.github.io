---
title: "Config::Model::models::PopCon(3)"
name: "config-model-models-popcon"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-popcon/"
description: "Config::Model::models::PopCon – Configuration class PopCon"
---

<p>Config::Model::models::PopCon – Configuration class PopCon</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>PARTICIPATE</h3>
<p>If you don't want to participate in the contest, say &quot;no&quot; and we won't send messages. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>0</dd>
</dl> <h3>ENCRYPT - support for encrypted submissions</h3>
<p>encrypt popcon submission. Eventually, this feature will be enabled by default. <i> Optional. Type enum. choice: 'no', 'maybe', 'yes'. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>no</dd>
</dl>
<p>Here are some explanations on the possible values:</p>
<dl> 
<dt>'maybe'</dt> 
<dd>encrypt if gpg is available</dd> 
<dt>'yes'</dt> 
<dd>try to encrypt and fail if gpg is not available</dd>
</dl> <h3>MAILTO - survey e-mail</h3>
<p>Specifies the address to e-mail statistics to each week. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>survey@popcon.debian.org</dd>
</dl> <h3>MAILFROM - forged sender email address</h3>
<p>MAILFROM is the forged sender email address you want to use in email submitted to the popularity-contest. If this is commented out, no From: or Sender: lines will be added to the outgoing mail, and it will be your MTA's job to add them. This is usually what you want.</p>
<p>If your MTA is misconfigured or impossible to configure correctly, and it always generates invalid From: and/or Sender: lines, you can force different results by setting MAILFROM here. This can cause problems with spam bouncers, so most people should leave it commented out. <i> Optional. Type uniline. </i></p> <h3>SUBMITURLS - list of urls to submit data to</h3>
<p>Space separated list of where to submit popularity-contest reports using http. <i> Optional. Type uniline. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>http://popcon.debian.org/cgi-bin/popcon.cgi</dd>
</dl> <h3>USEHTTP</h3>
<p>enables http reporting. Set this to 'yes' to enable it. <i> Optional. Type boolean. </i></p>
<dl> 
<dt>upstream_default value :</dt> 
<dd>1</dd>
</dl> <h3>HTTP_PROXY</h3>
<p>Allows one to specify an HTTP proxy server, the syntax is &quot;http://proxy:port&quot;. This overrides the environment variable http_proxy. <i> Optional. Type uniline. </i></p> <h3>MY_HOSTID</h3>
<p>Secret number that the popularity-contest receiver uses to keep track of your submissions. Whenever you send in a new entry, it overwrites the last one that had the same HOSTID.</p>
<p>This key was generated automatically so you should normally just leave it alone. <i> Optional. Type uniline. </i></p> <h3>DAY - day of week</h3>
<p>Only run on the given day, to spread the load on the server a bit. 0 is Sunday, 6 is Saturday. <i> Optional. Type integer. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Dominique Dumont</dt> 

</dl> <h2>COPYRIGHT</h2>
<dl> 
<dt>2010,2011 Dominique Dumont</dt> 

</dl> <h2>LICENSE</h2>
<dl> 
<dt>LGPL2</dt> 

</dl>
