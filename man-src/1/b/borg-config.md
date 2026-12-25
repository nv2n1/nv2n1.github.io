---
title: "borg-config(1)"
name: "borg-config"
section: "1"
letter: "b"
url: "/docs/linux/man/1-borg-config/"
description: "borg-config – get, set, and delete values in a repository or cache config file"
---

<p>borg-config - get, set, and delete values in a repository or cache config file</p> <h2>SYNOPSIS</h2>
<pre><code>borg [common options] config [options] [REPOSITORY] [NAME]
  [VALUE]</code></pre><h2>DESCRIPTION</h2>
<p>This command gets and sets options in a local repository or cache config file. For security reasons, this command only works on local repositories.</p>
<p>To delete a config value entirely, use <b>--delete</b>. To list the values of the configuration file or the default values, use <b>--list</b>. To get an existing key, pass only the key name. To set a key, pass both the key name and the new value. Keys can be specified in the format &quot;section.name&quot; or simply &quot;name&quot;; the section will default to &quot;repository&quot; and &quot;cache&quot; for the repo and cache configs, respectively.</p>
<p>By default, borg config manipulates the repository config file. Using <b>--cache</b> edits the repository cache's config file instead.</p> <h2>OPTIONS</h2>
<p>See <i>borg-common(1)</i> for common options of Borg commands.</p> <h3>arguments</h3> <dl> 
<dt><b>REPOSITORY</b></dt> 
<dd>repository to configure</dd> 
<dt><b>NAME</b></dt> 
<dd>name of config key</dd> 
<dt><b>VALUE</b></dt> 
<dd>new value for key</dd>
</dl><h3>options</h3> <dl> 
<dt><b>-c<i>,</i><b> --cache</b></b></dt> 
<dd>get and set values from the repo cache</dd> 
<dt><b>-d<b>,</b><b> --delete</b></b></dt> 
<dd>delete the key from the config file</dd> 
<dt><b>-l<b>,</b><b> --list</b></b></dt> 
<dd>list the configuration of the repo</dd>
</dl><h2>EXAMPLES</h2>
<p><b>Note:</b></p> <p>The repository &amp; cache config files are some of the only directly manipulable parts of a repository that aren't versioned or backed up, so be careful when making changes!</p>
<pre># find cache directory
$ cd ~/.cache/borg/$(borg config /path/to/repo id)
# reserve some space
$ borg config /path/to/repo additional_free_space 2G
# make a repo append-only
$ borg config /path/to/repo append_only 1
# set storage quota to 50 GB
$ borg config /path/to/repo storage_quota 50G
# set maximum segment size to 100 MiB (see &quot;Adjusting segment size&quot; in Usage Notes)
$ borg config /path/to/repo max_segment_size 104857600
</pre>
<h2>SEE ALSO</h2>
<p><i>borg-common(1)</i></p> <h2>Author</h2>
<p>The Borg Collective</p>
