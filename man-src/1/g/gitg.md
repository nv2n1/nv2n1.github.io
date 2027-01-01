---

title: "gitg(1)"
name: "gitg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gitg/"
description: "gitg – Git repository viewer"
---

<p>gitg – Git repository viewer</p> <h2>SYNOPSIS</h2>
<pre><code>gitg [OPTION]... [REPOSITORY]...</code></pre><h2>DESCRIPTION</h2>
<p><b>gitg</b> is a graphical user interface for git. It aims at being a small, fast and convenient tool to visualize the history of git repositories. Besides visualization, gitg also provides several utilities to manage your repository and commit your work.</p> <h2>OPTIONS</h2>
<p>Help Options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd>
</dl>
<p>Application Options:</p>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the application?s version</dd> 
<dt><b>--activity</b></dt> 
<dd>Start gitg with a particular activity</dd> 
<dt><b>-c</b>, <b>--commit</b></dt> 
<dd>Start gitg with the commit activity (shorthand for <b>--activity</b> commit)</dd> 
<dt><b>--no-wd</b></dt> 
<dd>Do not try to load a repository from the current working directory</dd> 
<dt><b>--standalone</b></dt> 
<dd>Run gitg in standalone mode</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>Select all commits by default in the history activity</dd> 
<dt><b>-b</b>, <b>--branches</b></dt> 
<dd>Select all branches by default in the history activity</dd> 
<dt><b>-r</b>, <b>--remotes</b></dt> 
<dd>Select all remotes by default in the history activity</dd> 
<dt><b>-t</b>, <b>--tags</b></dt> 
<dd>Select all tags by default in the history activity</dd> 
<dt><b>-s</b>, <b>--select-reference</b>=<i>REFERENCE</i></dt> 
<dd>Select the specified reference by default in the history activity</dd>
</dl>
<p><b>gitg</b> will try to load any REPOSITORY passed as command line argument (multiple paths can be passed).</p>
<p>If no repository is specified, <b>gitg</b> will try to open the repository specified by the <b>GIT_DIR</b> environment variable; if <b>GIT_DIR</b> is not set <b>gitg</b> will try to open the repository at the current working directory.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>GIT_DIR</b></p>
<p>If the <b>GIT_DIR</b> environment variable is set, and no repositories have been passed as command line arguments, then it specifies a path to use instead of the default <b>.git</b> for the base of the repository.</p> <h2>AUTHORS</h2>
<p>Jesse van den Kieboom &lt;jesse@icecrew.nl&gt; <br/> Alberto Fanjul &lt;albfan@gnome.org&gt;</p>
