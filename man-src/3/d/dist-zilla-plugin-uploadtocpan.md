---
title: "Dist::Zilla::Plugin::UploadToCPAN(3)"
name: "dist-zilla-plugin-uploadtocpan"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-uploadtocpan/"
description: "Dist::Zilla::Plugin::UploadToCPAN – upload the dist to CPAN"
---

<p>Dist::Zilla::Plugin::UploadToCPAN – upload the dist to CPAN</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>If loaded, this plugin will allow the release command to upload to the CPAN.</code></pre><h2>DESCRIPTION</h2>
<p>This plugin looks for configuration in your &quot;dist.ini&quot; or (more likely) &quot;~/.dzil/config.ini&quot;:</p>

<pre>  [%PAUSE]
  username = YOUR-PAUSE-ID
  password = YOUR-PAUSE-PASSWORD
</pre>
<p>If this configuration does not exist, it can read the configuration from &quot;~/.pause&quot;, in the same format that cpan-upload requires:</p>

<pre>  user YOUR-PAUSE-ID
  password YOUR-PAUSE-PASSWORD
</pre>
<p>If neither configuration exists, it will prompt you to enter your username and password during the BeforeRelease phase. Entering a blank username or password will abort the release.</p>
<p>You can't put your password in your <i>dist.ini</i>. C'mon now!</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>credentials_stash</h3>
<p>This attribute holds the name of a PAUSE stash that will contain the credentials to be used for the upload. By default, UploadToCPAN will look for a %PAUSE stash.</p> <h3>username</h3>
<p>This option supplies the user's PAUSE username. It will be looked for in the user's PAUSE configuration; if not found, the user will be prompted.</p> <h3>password</h3>
<p>This option supplies the user's PAUSE password. It cannot be provided via <i>dist.ini</i>. It will be looked for in the user's PAUSE configuration; if not found, the user will be prompted.</p> <h3>pause_cfg_file</h3>
<p>This is the name of the file containing your pause credentials. It defaults <i>.pause</i>. If you give a relative path, it is taken to be relative to &quot;pause_cfg_dir&quot;.</p> <h3>pause_cfg_dir</h3>
<p>This is the directory for resolving a relative &quot;pause_cfg_file&quot;. it defaults to the glob expansion of <i>~</i>.</p> <h3>pause_cfg</h3>
<p>This is a hashref of defaults loaded from <i>~/.pause</i> -- this attribute is subject to removal in future versions, as the config-loading behavior in CPAN::Uploader is improved.</p> <h3>subdir</h3>
<p>If given, this specifies a subdirectory under the user's home directory to which to upload. Using this option is not recommended.</p> <h3>upload_uri</h3>
<p>If given, this specifies an alternate URI for the PAUSE upload form. By default, the default supplied by CPAN::Uploader is used. Using this option is not recommended in most cases.</p> <h3>retries</h3>
<p>The number of retries to perform on upload failure (5xx response). The default is set to 3 by this plugin. This option will be passed to CPAN::Uploader.</p> <h3>retry_delay</h3>
<p>The number of seconds to wait between retries. The default is set to 5 seconds by this plugin. This option will be passed to CPAN::Uploader.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
