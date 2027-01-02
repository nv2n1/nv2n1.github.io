---
title: "lltag_config(5)"
name: "lltag_config"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lltag_config/"
description: "config – Configuration file for lltag"
---

<p>config – Configuration file for lltag</p>

 <h2>DESCRIPTION</h2>
<p>The following options may be stored in <i>/etc/lltag/config</i> or the user's <i>$HOME/.lltag/config</i>, or in any file passed with <i>--config</i>.</p>
<p>Such a configuration file may also be generated with <i>--gencfg</i>.</p>

 <h2>Obtaining tags</h2>
<p><i>format = <i>&quot;string&quot;</i></i></p>
<p>Add a user-defined format [<b>-R</b>]. Might be used multiple times. Default is to guess if no user-defined formats and no default field values are given.</p><p><i>guess = &lt;0/1&gt;</i></p><p>Try to guess if user-defined formats do not match [<b>-G</b>]. Default is <b>0</b> (<b>disabled</b>) when no user-defined formats and no explicit values are given.</p><p><i>tag = &lt;TAG=value&gt;</i></p><p>Add an explicit tag [<b>--tag</b>]. Might be used multiple times.</p>

 <h2>Tweaking filename parsing</h2>
<p><i>no_path = &lt;0/1&gt;</i></p>
<p>Do not use file path when matching filename [<b>-p</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>spaces = &lt;0/1&gt;</i></p><p>Allow no or multiple spaces [<b>--spaces</b>]. Default is <b>0</b> (<b>disabled</b>).</p>

 <h2>Cleaning obtained tags</h2>
<p><i>edit = &lt;0/1&gt;</i></p>
<p>Edit tags immediately [<b>--edit</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>maj = &lt;0/1&gt;</i></p><p>Upcase first letters of words in tags [<b>--maj</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>regexp = <i>&quot;s/from/to/&quot;</i></i></p><p>Replace <i>from</i> with <i>to</i> in all tags. <i>title,number:s/from/to/</i> replaces in title and number tags only. Might be used multiple times [<b>--regexp</b>]. Default is to not apply any regexp.</p><p><i>sep = <i>&quot;string&quot;</i></i></p><p>Replace |-separated strings with space in tags. Default is to not replace any separator.</p>

 <h2>Configuration of tag application</h2>
<p><i>type = &lt;mp3|ogg|flac|none&gt;</i></p>
<p>Force mp3, ogg of flac instead of by-extension detection [<b>--mp3</b>, <b>--ogg</b> and <b>--flac</b>]. Default is <b>none</b>.</p><p><i>clear_tags = &lt;0/1&gt;</i></p><p>Clear all tags of audio files. <b>[</b>--clear<b>].</b> Default is <b>0</b> (<b>disabled</b>).</p><p><i>append_tags = &lt;0/1&gt;</i></p><p>Append tags only instead of replacing old ones. [<b>--append</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>no_tagging = &lt;0/1&gt;</i></p><p>Do not actually tag files [<b>--no-tagging</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>preserve_time = &lt;0/1&gt;</i></p><p>Preserve file modification time during tagging [<b>--preserve-time</b>]. Default is <b>0</b> (<b>disabled</b>).</p>

 <h2>Renaming</h2>
<p><i>rename_format = <i>&quot;string&quot;</i></i></p>
<p>Rename file according to format [<b>--rename</b>]. Default is to not rename.</p><p><i>rename_min = &lt;0/1&gt;</i></p><p>Lowcase tags before renaming [<b>--rename-min</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>rename_regexp = <i>&quot;s/from/to/&quot;</i></i></p><p>Replace <i>from</i> with <i>to</i> in all tags before renaming. <i>title,number:s/from/to/</i> replaces in title and number tags only. Might be used multiple times [<b>--rename-regexp</b>]. Default is to not apply any regexp.</p><p><i>rename_sep = <i>&quot;string&quot;</i></i></p><p>Replace spaces with a string in tags before renaming [<b>--rename-sep</b>]. Default is to not replace any separator.</p><p><i>rename_slash = <i>&quot;string&quot;</i></i></p><p>Replace slashes with a string in tags before renaming [<b>--rename-slash</b>]. Default is to replace with a dash.</p><p><i>rename_ext = &lt;0/1&gt;</i></p><p>Assume the rename format provides an extension [<b>--rename-ext</b>]. Default is <b>0</b> (<b>disabled</b>).</p>

 <h2>Miscellaneous</h2>
<p><i>dry_run = &lt;0/1&gt;</i></p>
<p>Do nothing but show what would have been done [<b>--dry-run</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>yes = &lt;0/1&gt;</i></p><p>Tag without asking for confirmation when guessing and rename without asking for confirmation [<b>--yes</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>ask = &lt;0/1&gt;</i></p><p>Always ask for confirmation before tagging [<b>--ask</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>recursive = &lt;0/1&gt;</i></p><p>Recursively traverse all given subdirectories [<b>-R</b>]. Default is <b>0</b> (<b>disabled</b>).</p><p><i>verbose = &lt;integer&gt;</i></p><p>Message verbosity level [<b>-v</b> and <b>-q</b>]. Default is <b>0</b> (<b>only important messages</b>). Other possible values are <b>1</b> (<b>show usage information when a menu is displayed for the first time</b>) and <b>2</b> (<b>always show usage information before a menu appears</b>).</p>

 <h2>CDDB configuration</h2>
<p><i>cddb_server_name = hostname</i></p>
<p>Change the CDDB server name. Default is <b>www.freedb.org</b>.</p><p><i>cddb_server_port = &lt;port&gt;</i></p><p>Change the CDDB server port. Default is <b>80</b> (<b>HTTP</b>).</p>

 <h2>SEE ALSO</h2>
<p><b>lltag</b>(1)</p>
<p>The <i>config</i> template file provided within the documentation directory.</p>

 <h2>AUTHOR</h2>
<p>Brice Goglin</p>
