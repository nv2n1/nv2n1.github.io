---
title: "alr-toolchain(1)"
name: "alr-toolchain"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alr-toolchain/"
description: "alr-toolchain – Manage Alire-provided toolchains"
---

<p>alr-toolchain – Manage Alire-provided toolchains</p> <h2>SYNOPSIS</h2>
<pre><code>alr toolchain [options] [-u|--uninstall] [-i|--install crate[version set]] | --select [--local] [releases] [--disable-assistant]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--disable-assistant</dt> 
<dd>Disable autorun of selection assistant</dd> 
<dt>-i, --install</dt> 
<dd>Install one or more toolchain component</dd> 
<dt>--install-dir=<i>ARG</i></dt> 
<dd>Toolchain component(s) installation directory</dd> 
<dt>--local</dt> 
<dd>Store toolchain configuration in local workspace</dd> 
<dt>--select</dt> 
<dd>Run the toolchain selection assistant</dd> 
<dt>-u, --uninstall</dt> 
<dd>Uninstall one or more toolchain component</dd>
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
<p>Download toolchain elements, like GNAT and gprbuild, in the shared cache of the active configuration.</p>
<p>Run it without arguments to get a list of downloaded tools. Use <i>--select</i> without arguments to run the assistant to select the default toolchain for this configuration. Adding <i>--local</i> will instead make the selection apply only to the workspace (overriding a possible configuration- wide selection). Giving one or more releases argument will skip the assistant and set the release as the default. Specify <i>--install</i>/<i>--uninstall</i> and one or more crates name with optional version set to make available or remove a tool. Run `alr help toolchains` for further information about toolchain management and use.</p>
 <h2>SEE ALSO</h2>
<p><i>alr(1)</i>, <i>alr-config(1)</i>, <i>alr-printenv(1)</i>, <i>alr-version(1)</i>, <i>gprbuild(1)</i></p> <h2>AUTHOR</h2>
<p>Generated with generate-man from Alire execution</p>
