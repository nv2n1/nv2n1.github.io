---
title: "uwsm-plugins(3)"
name: "uwsm-plugins"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uwsm-plugins/"
description: "UWSM-plugins – Plugins for Universal Wayland Session Manager."
---

<p><b>UWSM-plugins</b> - Plugins for Universal Wayland Session Manager.</p> <h2>DESCRIPTION</h2>
<p>Shell plugins provide compositor-specific functions during environment preparation.</p>
<p>Located in <i>${PREFIX}</i><b>/share/uwsm/plugins/</b> and named <i>${__WM_BIN_ID__}</i><b>.sh</b>, they should only contain specifically named functions.</p>
<p><b>${__WM_BIN_ID__}</b> is derived from the item 0 of compositor command line by applying <b>s/(^[^a-zA-Z]|[^a-zA-Z0-9_])+/_/</b> and converting to lower case.</p>
<p>It is used as plugin id and suffix in function names.</p> <h3>Variables available to plugins</h3>
<p><b>__WM_ID__</b></p>
<p>compositor ID, effective first argument of <b>start</b>.</p><p><b>__WM_ID_UNIT_STRING__</b></p><p>compositor ID escaped for systemd unit name.</p><p><b>__WM_BIN_ID__</b></p><p>processed first item of compositor argv.</p><p><b>__WM_DESKTOP_NAMES__</b></p><p><b>:</b>-separated desktop names from <b>DesktopNames=</b> of entry and <b>-D</b> CLI argument.</p><p><b>__WM_FIRST_DESKTOP_NAME__</b></p><p>first of the above.</p><p><b>__WM_DESKTOP_NAMES_LOWERCASE__</b></p><p>same as <b>__WM_DESKTOP_NAMES__</b>, but in lower case.</p><p><b>__WM_FIRST_DESKTOP_NAME_LOWERCASE__</b></p><p>first of the above.</p><p><b>__WM_DESKTOP_NAMES_EXCLUSIVE__</b></p><p>(<b>true</b>|<b>false</b>) indicates that <b>__WM_DESKTOP_NAMES__</b> came from CLI argument and are marked as exclusive.</p><p><b>__OIFS__</b></p><p>contains shell default field separator (<i>space</i>, <i>tab</i>, <i>newline</i>) for convenient restoring.</p> <h3>Standard functions</h3>
<p><b>load_wm_env</b></p>
<p>standard function for loading env files</p><p><b>process_config_dirs</b></p><p>iterates over XDG Config hierarchy and system part of XDG Data hierarchy (decreasing priority)</p><p><b>process_config_dirs_reversed</b></p><p>(called by <b>load_wm_env</b>), same as <b>process_config_dirs</b> but in reverse (increasing priority)</p><p><b>in_each_config_dir_reversed</b></p><p>called by <b>process_config_dirs_reversed</b> for each config dir as <b>$1</b>, loads <b>uwsm/env</b>, <b>uwsm/env.d/</b>*, <b>uwsm/env-</b><i>${desktop}</i>, <b>uwsm/env-</b><i>${desktop}</i><b>.d/</b>* files</p><p><b>in_each_config_dir</b></p><p>called by <b>process_config_dirs</b> for each config dir as <b>$1</b>, does nothing ATM</p><p><b>source_file</b></p><p>sources <b>$1</b> file if exists, providing messages for log.</p>
<p>See code inside <b>uwsm/main.py</b> for more auxiliary functions.</p> <h3>Functions that can be added by plugins</h3>
<p><b>quirks__</b>$<i>{__WM_BIN_ID__}</i> <br/> called before env loading.</p>
<p>These functions will be called instead of standard functions if defined:</p>
<p><b>load_wm_env__</b>$<i>{__WM_BIN_ID__}</i> <br/> <b>process_config_dirs_reversed__</b>$<i>{__WM_BIN_ID__}</i> <br/> <b>in_each_config_dir_reversed__</b>$<i>{__WM_BIN_ID__}</i> <br/> <b>process_config_dirs__</b>$<i>{__WM_BIN_ID__}</i> <br/> <b>in_each_config_dir__</b>$<i>{__WM_BIN_ID__}</i></p>
<p>Original functions are still available for calling explicitly if combined effect is needed.</p>
<p>Example:</p>
 <pre>#!/bin/false
# function to make arbitrary actions before loading environment
quirks__my_cool_wm() {
  # here additional vars can be set or unset
  export I_WANT_THIS_IN_SESSION=yes
  unset I_DO_NOT_WANT_THAT
  # or prepare a config for compositor
  # or set a var to modify what sourcing uwsm/env, uwsm/env-${__WM_ID__}
  # in the next stage will do
  ...
}
in_each_config_dir_reversed__my_cool_wm() {
  # custom mechanism for loading of env files (or a stub)
  # replaces standard function, but we want it also
  # so call it explicitly
  in_each_config_dir_reversed &quot;$1&quot;
  # and additionally source our file
  source_file &quot;${1}/${__WM_ID__}/env&quot;
}</pre>
