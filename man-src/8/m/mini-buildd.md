---
title: "mini-buildd(8)"
name: "mini-buildd"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mini-buildd/"
description: "mini-buildd – Once minimal Debian build and repository daemon"
---

<p>mini-buildd – Once minimal Debian build and repository daemon</p> <h2>DESCRIPTION</h2>
<p>usage: mini-buildd [-h] [--version] [-l LOG_LEVEL] [-U DEDICATED_USER]</p>
<dl> 
 
<dd>[-N HOSTNAME] [-E HTTP_ENDPOINT [HTTP_ENDPOINT ...]] [-S SMTP] [-H HOME] [-d OPTION,..] [-P PASSWORD] [-D APP[.MODEL]] [-L FILE] [-R]</dd>
</dl>
<p>Once minimal Debian build and repository daemon</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-l</b>, <b>--log-level</b> LOG_LEVEL</dt> 
<dd>set log level (if none given, ['WARNING', 'mini_buildd.INFO'] is applied by default). May also be given as ``&lt;logger&gt;.&lt;level&gt;`` to effect individual loggers only, and multiple times (check existing logs for actual logger names). (default: None)</dd> 
<dt><b>-U</b>, <b>--dedicated-user</b> DEDICATED_USER</dt> 
<dd>Force a custom dedicated user name (to run as a different user than 'mini-buildd'). (default: mini-buildd)</dd>
</dl> <h3>daemon arguments:</h3>
<dl> 
<dt><b>-N</b>, <b>--hostname</b>, <b>--fqdn</b> HOSTNAME</dt> 
<dd>Custom public (fully qualified) hostname used for all services (uses host's FQDN if none given). (default: None)</dd> 
<dt><b>-E</b>, <b>--http-endpoint</b> HTTP_ENDPOINT [HTTP_ENDPOINT ...]</dt> 
<dd>HTTP Server Endpoint:</dd>
<dd>Twisted-style Network Server Endpoint</dd> 
 
<dd>See: https://twistedmatrix.com/documents/current/core/howto/endpoints.html#servers</dd> 
 
<dd>Notation Examples::</dd></dl>
<dl> 
<dt>'tcp6:port=8066'</dt> 
<dd>: Unencrypted, bind on all interfaces.</dd> 
<dt>'ssl:port=8066:privateKey=KEY_PATH:certKey=CERT_PATH': Encrypted, bind on all interfaces.</dt> 
<dd>'tcp6:interface=localhost:port=8066' : Unencrypted, bind on localhost only.</dd>
<dd>You may give multiple endpoints <b>--</b> the first endpoint given will be the primary.</dd> 
 
<dd>(default: ['tcp6:port=8066']), not (default: None)</dd></dl>
<dl> 
<dt><b>-S</b>, <b>--smtp</b> SMTP</dt> 
<dd>SMTP credentials in format '[USER]:[PASSWORD]@smtp|ssmtp://HOST:PORT'. (default: :@smtp://localhost:25)</dd> 
<dt><b>-H</b>, <b>--home</b> HOME</dt> 
<dd>Run with this home dir (you may use '~' for user expansion). The only use case to change this for debugging, really. (default: ~)</dd>
</dl> <h3>logging and debugging arguments:</h3>
<dl> 
<dt><b>-d</b>, <b>--debug</b> OPTION,..</dt> 
<dd>Comma-separated list of special debugging options: 'webapp' (put web application [django] in debug mode), 'sbuild' (run sbuild in debug mode), 'keep' (keep temporary directories). (default: )</dd>
</dl> <h3>database arguments:</h3>
<dl> 
<dt><b>-P</b>, <b>--set-admin-password</b> PASSWORD</dt> 
<dd>Update password for superuser ('admin'); user is created if non-existent yet. (default: None)</dd> 
<dt><b>-D</b>, <b>--dumpdata</b> APP[.MODEL]</dt> 
<dd>Dump database contents for app[.MODEL] as JSON file (see 'django-admin dumpdata'). (default: None)</dd> 
<dt><b>-L</b>, <b>--loaddata</b> FILE</dt> 
<dd>INTERNAL USE ONLY, use with care! Load JSON file into database (see 'django-admin loaddata'). (default: None)</dd> 
<dt><b>-R</b>, <b>--remove-system-artifacts</b></dt> 
<dd>INTERNAL USE ONLY, use with care! Bulk-remove associated data of all objects that might have produced artifacts on the system. (default: False)</dd>
</dl>
<p>See also: Online manual, usually at http://localhost:8066/static/manual/.</p>
