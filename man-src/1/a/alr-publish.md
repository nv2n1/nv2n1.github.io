---
title: "alr-publish(1)"
name: "alr-publish"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-publish/"
description: "alr-publish – Help with the publication of a new release"
---

<p>alr-publish – Help with the publication of a new release</p> <h2>SYNOPSIS</h2>
<pre><code>alr publish [options] [--skip-build] [--tar] [--manifest &lt;file&gt;] [&lt;URL&gt; [commit]]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--manifest=<i>ARG</i></dt> 
<dd>Selects a manifest file other than ./alire.toml</dd> 
<dt>--tar</dt> 
<dd>Start the publishing assistant to create a source archive from a local directory</dd> 
<dt>--trusted-sites</dt> 
<dd>Print a list of trusted git repository sites</dd> 
<dt>--skip-build</dt> 
<dd>Skip the build check step</dd>
</dl> <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt>-c, --config=<i>ARG</i></dt> 
<dd>Override configuration folder location</dd> 
<dt>-f, --force</dt> 
<dd>Keep going after a recoverable troublesome situation</dd> 
<dt>-h, --help</dt> 
<dd>Display general or command-specific help</dd> 
<dt>-n, --non-interactive</dt> 
<dd>Assume default answers for all user prompts</dd> 
<dt>--no-color</dt> 
<dd>Disables colors in output</dd> 
<dt>--no-tty</dt> 
<dd>Disables control characters in output</dd> 
<dt>--prefer-oldest</dt> 
<dd>Prefer oldest versions instead of newest when resolving dependencies</dd> 
<dt>--version</dt> 
<dd>Displays version and exits</dd> 
<dt>-q</dt> 
<dd>Limit output to errors</dd> 
<dt>-v</dt> 
<dd>Be more verbose (use twice for extra detail)</dd> 
<dt>-d, --debug[]</dt> 
<dd>Enable debug-specific log messages</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Checks a release and generates an index manifest</p>
<p>See full details at https://github.com/alire-project/alire/blob/master/doc/publishing.md URL is an optional path to a remote source archive, or a local or remote git repository. For the common use case of a github-hosted repository, issue `alr publish` after committing and pushing the new release version. Use <i>--tar</i> to create a source archive ready to be uploaded. Use <i>--manifest</i> to use metadata in a non-default file. See the above link for help with other scenarios.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
