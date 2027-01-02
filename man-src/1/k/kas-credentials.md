---
title: "kas-credentials(1)"
name: "kas-credentials"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kas-credentials/"
description: "kas-credentials – kas credential handling"
---

<p>kas-credentials – kas credential handling</p> <h2>CREDENTIAL HANDLING</h2>
<p>kas provides various mechanisms to inject credentials into the build. By using Environment Variables, a fine grained control is possible. All credentials are made available both to KAS, as well as inside the build environment. However, not all mechanisms are natively supported by all tools. As kas might need to modify credentials and config files, these are copied into the isolated environment first.</p>
<p><b>Note:</b></p> <p>In general, file based credentials (e.g. <b>.netrc</b>) are only copied if explicitly requested by setting the corresponding environment variable. Environment variable based credentials are automatically forwarded.</p><p>For details about credential related environment variables, see <b>kas(1)</b>.</p> <h3>AWS Configuration</h3>
<p>For AWS, conventional AWS config files, AWS SSO as well as the environment variable controlled OAuth 2.0 workflow are supported. Note, that KAS internally rewrites the <b>AWS_*</b> environment variables into a AWS config file to also support older versions of bitbake.</p>
<p><b>Note:</b></p> <p>When using <b>AWS_CONFIG_FILE</b> the entire content of <b>~/.aws/sso/cache</b> directory is copied into the kas workspace. This might expose all active user sessions, including those not defined in the <b>AWS_CONFIG_FILE</b>. To mitigate security risks, log out of unnecessary profiles before starting a build or use a separate system account to run the build.</p><h3>Git Configuration</h3>
<p>A <b>.gitconfig</b> file can be used to provide credentials as well as URL rewrites of git repositories (<b>insteadof</b>). In addition, credential helpers can be used by setting the corresponding environment variables. These are added to the <b>.gitconfig</b> file as well. To support the patching of git repositories, kas injects a <b>[user]</b> section, possibly overwriting an existing one. After patching, the original user is restored (if set).</p>
<p>When running in a GitHub Action or GitLab CI job, the <b>.gitconfig</b> file is automatically injected. Otherwise, the environment variable <b>GITCONFIG_FILE</b> needs to point to the <i>.gitconfig</i> kas should use.</p> <h3>Git credential cache</h3>
<p>You can share git credentials with the kas-container by using the Git credential cache helper. This allows credentials to be securely stored in memory via a background daemon and reused across Git operations without re-entering them or writing them to disk in plain text.</p>
<p>For a full description of the available options, refer to the official git-credential-cache documentation &lt;https://git-scm.com/docs/git-credential-cache&gt;.</p>
<p>Enable credential caching on your host machine with a command like:</p> 
<pre>git config --global credential.helper 'cache --timeout=86400'
</pre>
<p><b>Note:</b></p> <p>The <b>--timeout</b> value (in seconds) controls how long credentials are kept in the cache after the last use. The value <b>86400</b> (24 hours) is just an example. Adjust it to fit your workflow and security requirements.</p><p>From the host, perform a Git operation that requires authentication, such as a <b>git pull</b> against a password-protected repository:</p> 
<pre>git pull
</pre>
<p>After entering your credentials once, Git will store them and make them available through a background daemon that exposes a Unix socket.</p>
<p>You should see a running process similar to this on your host:</p> 
<pre>/usr/lib/git-core/git credential-cache--daemon $HOME/.cache/git/credential/socket
</pre>
<p>Now you can launch the kas container passing the socket path via <b>--git-credential-socket</b>, or equivalently by setting the <b>KAS_GIT_CREDENTIAL_SOCKET</b> environment variable:</p> 
<pre>kas-container --git-credential-socket $HOME/.cache/git/credential/socket &lt;other options...&gt;
</pre>
<p><b>Note:</b></p> <p>The <b>git credential-cache</b> daemon supports custom socket paths via the <b>--socket</b> flag. This allows running a separate daemon per repository, enabling credential isolation between projects. To use this, start the daemon explicitly with a custom socket path and pass that path to <b>--git-credential-socket</b>.</p><h3>GitHub Actions</h3>
<p>In combination with the webfactory/ssh-agent &lt;https://github.com/webfactory/ssh-agent&gt; action, this automatically makes the required credentials available to kas and bitbake.</p> <h3>GitLab CI</h3>
<p>When running in the GitLab CI, the <b>CI_JOB_TOKEN</b> can be used to access git repositories via https. If <b>CI_SERVER_HOST</b> is also set, kas automatically adds this token to the <b>.netrc</b> file, where it is picked up by git. Further, kas configures git to automatically rewrite the URLs of the repositories to clone via https for repos stored on the same server. Technically this is achieved by adding <i>insteadof</i> entries to the <b>.gitconfig</b> file.</p>
<p>For backwards compatibility, the git rewrite rules are only added if <b>.gitconfig</b> does not exist and no SSH configuration is provided (either via the kas <b>SSH_</b> variables or using <b>.ssh/config</b>).</p>
<p>If the <b>CI_REGISTRY</b>, <b>CI_REGISTRY_USER</b> and <b>CI_JOB_TOKEN</b> variables are set, kas automatically creates a login file for the container registry at <b>~/.docker/config.json</b>. This file is compatible with docker, podman and even skopeo.</p>
<p><b>Note:</b></p> <p>Make sure to assign the correct permissions to the <b>CI_JOB_TOKEN</b>. For details, see GitLab CI/CD job token &lt;https://docs.gitlab.com/ee/ci/jobs/ci_job_token.html&gt;.</p><h3>Container Registry Authentication File</h3>
<p>A file named <b>config.json</b> is saved as <b>.docker/config.json</b> in the kas home directory. It contains credentials for the container registry login. The syntax is described in the containers-auth.json specification &lt;https://github.com/containers/image/blob/main/docs/containers-auth.json.5.md&gt;. The authentication file is compatible with docker, podman and skopeo. When running in the GitLab CI, the <b>CI_JOB_TOKEN</b> is appended to automatically grant access according to the job permissions.</p> <h3>Netrc File</h3>
<p>A <b>.netrc</b> file can be used to provide credentials for git or the HTTP(S) / FTP fetcher. When running in the GitLab CI, the <b>CI_JOB_TOKEN</b> is appended to automatically grant access to repositories that can be accessed by the user that triggered the CI pipeline.</p> <h3>SSH</h3>
<p>The ssh folder of the calling user is automatically shared with kas. This is currently not controllable, as ssh does not obey the <b>$HOME</b> variable. This can be used to inject both credentials, as well as ssh configuration items into the kas environment.</p>
<p><b>Note:</b></p> <p>Modifications to the <b>.ssh/config</b> file are only performed if the file is not present yet. In well-known CI environments, kas also disables ssh host key checking when <b>SSH_PRIVATE_KEY</b> or <b>SSH_PRIVATE_KEY_FILE</b> is set. Because this change persists across kas invocations, kas does not apply it in local environments, starting with kas <b>5.4</b>.</p><p>In addition, an external ssh-agent can be made available in the kas environment by setting the <b>SSH_AUTH_SOCK</b> environment variable. As an alternative, ssh private keys can be added to an internal ssh agent by setting <b>SSH_PRIVATE_KEY</b> or <b>SSH_PRIVATE_KEY_FILE</b>.</p>
<p><b>Note:</b></p> <p>The use of an external ssh agent cannot be combined with options that require an internal ssh agent.</p><h2>KAS</h2>
<p>Part of the <b>kas(1)</b> suite.</p> <h2>Author</h2>
<p>Daniel Wagner, Jan Kiszka, Claudius Heine</p> <h2>Copyright</h2>
<p>Siemens and contributors, 2017-2025</p>
