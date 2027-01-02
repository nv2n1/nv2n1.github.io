---
title: "GitLab::API::v4::Config(3)"
name: "gitlab-api-v4-config"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gitlab-api-v4-config/"
description: "GitLab::API::v4::Config – Load configuration from a file, environment, and/or CLI options."
---

<p>GitLab::API::v4::Config – Load configuration from a file, environment, and/or CLI options.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GitLab::API::v4;
    use GitLab::API::v4::Config;
    
    my $config = GitLab::API::v4::Config-&gt;new();
    my $api = GitLab::API::v4-&gt;new( $config-&gt;args() );</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by gitlab-api-v4 to load configuration.</p>
<p>If you are using GitLab::API::v4 directly then this module will not be automatically used, but you are welcome to explicitly use it as shown in the &quot;SYNOPSIS&quot;.</p> <h2>ARGUMENTS</h2> <h3>file</h3>
<p>The file to load configuration from. The file should hold valid JSON.</p>
<p>By default this will be set to &quot;.gitlab-api-v4-config&quot; in the current user's home directory.</p>
<p>This can be overridden with the &quot;GITLAB_API_V4_CONFIG_FILE&quot; environment variable or the &quot;--config-file=...&quot; command line argument.</p> <h2>ATTRIBUTES</h2> <h3>opt_args</h3>
<p>Returns a hashref of arguments derived from command line options.</p>
<p>Supported options are:</p>

<pre>    --config_file=...
    --url=...
    --private-token=...
    --access-token=...
    --retries=...
</pre>
<p>Note that the options are read from, and removed from, @ARGV. Due to this the arguments are saved internally and re-used for all instances of this class so that there are no weird race conditions.</p> <h3>env_args</h3>
<p>Returns a hashref of arguments derived from environment variables.</p>
<p>Supported environment variables are:</p>

<pre>    GITLAB_API_V4_CONFIG_FILE
    GITLAB_API_V4_URL
    GITLAB_API_V4_PRIVATE_TOKEN
    GITLAB_API_V4_ACCESS_TOKEN
    GITLAB_API_V4_RETRIES
</pre> <h3>file_args</h3>
<p>Returns a hashref of arguments gotten by decoding the JSON in the &quot;file&quot;.</p> <h3>args</h3>
<p>Returns a final, combined, hashref of arguments containing everything in &quot;opt_args&quot;, &quot;env_args&quot;, and &quot;file_args&quot;. If there are any duplicate arguments then &quot;opt_args&quot; has highest precedence, &quot;env_args&quot; is next, and at the bottom is &quot;file_args&quot;.</p> <h2>METHODS</h2> <h3>get_options</h3> <h3>configure</h3>
<p>When called this method interactively prompts the user for argument values and then encodes them as JSON and stores them in &quot;file&quot;. The file will be chmod'ed 0600 so that only the current user may read or write to the file.</p> <h2>SUPPORT</h2>
<p>See &quot;SUPPORT&quot; in GitLab::API::v4.</p> <h2>AUTHORS</h2>
<p>See &quot;AUTHORS&quot; in GitLab::API::v4.</p> <h2>LICENSE</h2>
<p>See &quot;LICENSE&quot; in GitLab::API::v4.</p>
