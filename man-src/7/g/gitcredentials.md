---
title: "gitcredentials(7)"
name: "gitcredentials"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gitcredentials/"
description: "gitcredentials – Providing usernames and passwords to Git"
---

<p>gitcredentials – Providing usernames and passwords to Git</p> <h2>SYNOPSIS</h2>
<pre><code>git config credential.https://example.com.username myusername
git config credential.helper "$helper $options"</code></pre><h2>DESCRIPTION</h2>
<p>Git will sometimes need credentials from the user in order to perform operations; for example, it may need to ask for a username and password in order to access a remote repository over HTTP. Some remotes accept a personal access token or OAuth access token as a password. This manual describes the mechanisms Git uses to request these credentials, as well as some features to avoid inputting these credentials repeatedly.</p> <h2>REQUESTING CREDENTIALS</h2>
<p>Without any credential helpers defined, Git will try the following strategies to ask the user for usernames and passwords:</p>

<p>1.If the <b>GIT_ASKPASS</b> environment variable is set, the program specified by the variable is invoked. A suitable prompt is provided to the program on the command line, and the user’s input is read from its standard output.</p>

<p>2.Otherwise, if the <b>core.askPass</b> configuration variable is set, its value is used as above.</p>

<p>3.Otherwise, if the <b>SSH_ASKPASS</b> environment variable is set, its value is used as above.</p>

<p>4.Otherwise, the user is prompted on the terminal.</p> <h2>AVOIDING REPETITION</h2>
<p>It can be cumbersome to input the same credentials over and over. Git provides two methods to reduce this annoyance:</p>

<p>1.Static configuration of usernames for a given authentication context.</p>

<p>2.Credential helpers to cache or store passwords, or to interact with a system password wallet or keychain.</p>
<p>The first is simple and appropriate if you do not have secure storage available for a password. It is generally configured by adding this to your config:</p>
 <pre>[credential &quot;https://example.com&quot;]
        username = me</pre> 
<p>Credential helpers, on the other hand, are external programs from which Git can request both usernames and passwords; they typically interface with secure storage provided by the OS or other programs. Alternatively, a credential-generating helper might generate credentials for certain servers via some API.</p>
<p>To use a helper, you must first select one to use (see below for a list).</p>
<p>You may also have third-party helpers installed; search for <b>credential-*</b> in the output of <b>git</b> <b>help</b> <b>-a</b>, and consult the documentation of individual helpers. Once you have selected a helper, you can tell Git to use it by putting its name into the credential.helper variable.</p>

<p>1.Find a helper.</p> <pre>$ git help -a | grep credential-
credential-foo</pre>  
<p>2.Read its description.</p> <pre>$ git help credential-foo</pre>  
<p>3.Tell Git to use it.</p> <pre>$ git config --global credential.helper foo</pre>  <h3>Available helpers</h3>
<p>Git currently includes the following helpers:</p>
<p>cache</p>
<p>Cache credentials in memory for a short period of time. See <b><a href="/docs/linux/man/1-git-credential-cache/">git-credential-cache</a></b>(1) for details.</p>
<p>store</p>
<p>Store credentials indefinitely on disk. See <b><a href="/docs/linux/man/1-git-credential-store/">git-credential-store</a></b>(1) for details.</p>
<p>Popular helpers with secure persistent storage include:</p>

<p>•git-credential-libsecret (Linux)</p>

<p>•git-credential-osxkeychain (macOS)</p>

<p>•git-credential-wincred (Windows)</p>

<p>•<b>Git Credential Manager</b>[1] (cross platform, included in Git for Windows)</p>
<p>The community maintains a comprehensive list of Git credential helpers at <b>https://git-scm.com/doc/credential-helpers</b>.</p> <h3>OAuth</h3>
<p>An alternative to inputting passwords or personal access tokens is to use an OAuth credential helper. Initial authentication opens a browser window to the host. Subsequent authentication happens in the background. Many popular Git hosts support OAuth.</p>
<p>Popular helpers with OAuth support include:</p>

<p>•<b>Git Credential Manager</b>[1] (cross platform, included in Git for Windows)</p>

<p>•<b>git-credential-oauth</b>[2] (cross platform, included in many Linux distributions)</p> <h2>CREDENTIAL CONTEXTS</h2>
<p>Git considers each credential to have a context defined by a URL. This context is used to look up context-specific configuration, and is passed to any helpers, which may use it as an index into secure storage.</p>
<p>For instance, imagine we are accessing <b>https://example.com/foo.git</b>. When Git looks into a config file to see if a section matches this context, it will consider the two a match if the context is a more-specific subset of the pattern in the config file. For example, if you have this in your config file:</p>
 <pre>[credential &quot;https://example.com&quot;]
        username = foo</pre> 
<p>then we will match: both protocols are the same and both hosts are the same. However, this context would not match:</p>
 <pre>[credential &quot;https://kernel.org&quot;]
        username = foo</pre> 
<p>because the hostnames differ. Nor would it match <b>foo.example.com</b>; Git compares hostnames exactly, without considering whether two hosts are part of the same domain. Likewise, a config entry for <b>http://example.com</b> would not match: Git compares the protocols exactly. However, you may use wildcards in the domain name and other pattern matching techniques as with the <b>http.</b><i>&lt;URL&gt;</i><b>.*</b> options.</p>
<p>If the &quot;pattern&quot; URL does include a path component, then this must match as a prefix path: the context <b>https://example.com/bar</b> will match a config entry for <b>https://example.com/bar/baz.git</b> but will not match a config entry for <b>https://example.com/other/repo.git</b> or <b>https://example.com/barry/repo.git</b> (even though it is a string prefix).</p> <h2>CONFIGURATION OPTIONS</h2>
<p>Options for a credential context can be configured either in <b>credential.*</b> (which applies to all credentials), or <b>credential.</b><i>&lt;URL&gt;</i><b>.*</b>, where &lt;URL&gt; matches the context as described above.</p>
<p>The following options are available in either location:</p>
<p>helper</p>
<p>The name of an external credential helper, and any associated options. If the helper name is not an absolute path, then the string <b>git</b> <b>credential-</b> is prepended. The resulting string is executed by the shell (so, for example, setting this to <b>foo</b> <b>--option=bar</b> will execute <b>git</b> <b>credential-foo</b> <b>--option=bar</b> via the shell. See the manual of specific helpers for examples of their use.</p><p>If there are multiple instances of the <b>credential.helper</b> configuration variable, each helper will be tried in turn, and may provide a username, password, or nothing. Once Git has acquired both a username and a non-expired password, no more helpers will be tried.</p>
<p>If <b>credential.helper</b> is configured to the empty string, this resets the helper list to empty (so you may override a helper set by a lower-priority config file by configuring the empty-string helper, followed by whatever set of helpers you would like).</p> <p>username</p>
<p>A default username, if one is not provided in the URL.</p>
<p>useHttpPath</p>
<p>By default, Git does not consider the &quot;path&quot; component of an http URL to be worth matching via external helpers. This means that a credential stored for <b>https://example.com/foo.git</b> will also be used for <b>https://example.com/bar.git</b>. If you do want to distinguish these cases, set this option to <b>true</b>.</p> <h2>CUSTOM HELPERS</h2>
<p>You can write your own custom helpers to interface with any system in which you keep credentials.</p>
<p>Credential helpers are programs executed by Git to fetch or save credentials from and to long-term storage (where &quot;long-term&quot; is simply longer than a single Git process; e.g., credentials may be stored in-memory for a few minutes, or indefinitely on disk).</p>
<p>Each helper is specified by a single string in the configuration variable <b>credential.helper</b> (and others, see <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). The string is transformed by Git into a command to be executed using these rules:</p>

<p>1.If the helper string begins with &quot;!&quot;, it is considered a shell snippet, and everything after the &quot;!&quot; becomes the command.</p>

<p>2.Otherwise, if the helper string begins with an absolute path, the verbatim helper string becomes the command.</p>

<p>3.Otherwise, the string &quot;git credential-&quot; is prepended to the helper string, and the result becomes the command.</p>
<p>The resulting command then has an &quot;operation&quot; argument appended to it (see below for details), and the result is executed by the shell.</p>
<p>Here are some example specifications:</p>
 <pre># run &quot;git credential-foo&quot;
[credential]
        helper = foo
# same as above, but pass an argument to the helper
[credential]
        helper = &quot;foo --bar=baz&quot;
# the arguments are parsed by the shell, so use shell
# quoting if necessary
[credential]
        helper = &quot;foo --bar='whitespace arg'&quot;
# store helper (discouraged) with custom location for the db file;
# use `--file ~/.git-secret.txt`, rather than `--file=~/.git-secret.txt`,
# to allow the shell to expand tilde to the home directory.
[credential]
        helper = &quot;store --file ~/.git-secret.txt&quot;
# you can also use an absolute path, which will not use the git wrapper
[credential]
        helper = &quot;/path/to/my/helper --with-arguments&quot;
# or you can specify your own shell snippet
[credential &quot;https://example.com&quot;]
        username = your_user
        helper = &quot;!f() { test \&quot;$1\&quot; = get &amp;&amp; echo \&quot;password=$(cat $HOME/.secret)\&quot;; }; f&quot;</pre> 
<p>Generally speaking, rule (3) above is the simplest for users to specify. Authors of credential helpers should make an effort to assist their users by naming their program &quot;git-credential-$NAME&quot;, and putting it in the <b>$PATH</b> or <b>$GIT_EXEC_PATH</b> during installation, which will allow a user to enable it with <b>git</b> <b>config</b> <b>credential.helper</b> <b>$NAME</b>.</p>
<p>When a helper is executed, it will have one &quot;operation&quot; argument appended to its command line, which is one of:</p>
<p><b>get</b></p>
<p>Return a matching credential, if any exists.</p>
<p><b>store</b></p>
<p>Store the credential, if applicable to the helper.</p>
<p><b>erase</b></p>
<p>Remove matching credentials, if any, from the helper’s storage.</p>
<p>The details of the credential will be provided on the helper’s stdin stream. The exact format is the same as the input/output format of the <b>git</b> <b>credential</b> plumbing command (see the section <b>INPUT/OUTPUT</b> <b>FORMAT</b> in <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) for a detailed specification).</p>
<p>For a <b>get</b> operation, the helper should produce a list of attributes on stdout in the same format (see <b><a href="/docs/linux/man/1-git-credential/">git-credential</a></b>(1) for common attributes). A helper is free to produce a subset, or even no values at all if it has nothing useful to provide. Any provided attributes will overwrite those already known about by Git’s credential subsystem. Unrecognised attributes are silently discarded.</p>
<p>While it is possible to override all attributes, well behaving helpers should refrain from doing so for any attribute other than username and password.</p>
<p>If a helper outputs a <b>quit</b> attribute with a value of <b>true</b> or <b>1</b>, no further helpers will be consulted, nor will the user be prompted (if no credential has been provided, the operation will then fail).</p>
<p>Similarly, no more helpers will be consulted once both username and password had been provided.</p>
<p>For a <b>store</b> or <b>erase</b> operation, the helper’s output is ignored.</p>
<p>If a helper fails to perform the requested operation or needs to notify the user of a potential issue, it may write to stderr.</p>
<p>If it does not support the requested operation (e.g., a read-only store or generator), it should silently ignore the request.</p>
<p>If a helper receives any other operation, it should silently ignore the request. This leaves room for future operations to be added (older helpers will just ignore the new requests).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Git Credential Manager</dd>
</dl>
<p>https://github.com/git-ecosystem/git-credential-manager</p>
<dl> 
<dt> 2.</dt> 
<dd>git-credential-oauth</dd>
</dl>
<p>https://github.com/hickford/git-credential-oauth</p>
