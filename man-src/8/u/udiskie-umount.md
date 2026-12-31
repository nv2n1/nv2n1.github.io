---
title: "udiskie-umount(8)"
name: "udiskie-umount"
section: "8"
letter: "u"
url: "/docs/linux/man/8-udiskie-umount/"
description: "udiskie – automounter for removable media"
---

<p>udiskie – automounter for removable media</p> <h2>SYNOPSIS</h2>
<p>udiskie [OPTIONS]</p><pre><code>udiskie-mount [OPTIONS] (-a | DEVICE...)
udiskie-umount [OPTIONS] (-a | PATH...)</code></pre><h2>DESCRIPTION</h2>
<p><b>udiskie</b> is an udisks2 front-end written in python. Its main purpose is automatically mounting removable media, such as CDs or flash drives. It has optional mount notifications, a GTK tray icon and user level CLIs for manual mount and unmount operations. The media will be mounted in a new directory under <i>/media</i> or <i>/run/media/USER/</i>, using the device name if possible.</p> <h2>COMMON OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Show help message and exit.</p>
<p><b>-V, --version</b></p>
<p>Show help message and exit.</p>
<p><b>-v, --verbose</b></p>
<p>Verbose output.</p>
<p><b>-q, --quiet</b></p>
<p>Quiet output.</p>
<p><b>-c FILE, --config=FILE</b></p>
<p>Specify config file.</p>
<p><b>-C, --no-config</b></p>
<p>Don’t use any config file.</p> <h2>SHARED MOUNT AND DAEMON OPTIONS</h2>
<p><b>-p COMMAND, --password-prompt=COMMAND</b></p>
<p>Password retrieval command. The string is formatted with the device attributes as keyword arguments, e.g.:</p> <pre>-p &quot;zenity --entry --hide-text --text 'Enter password for {device_presentation}:'&quot;</pre> <p><b>-P, --no-password-prompt</b></p>
<p>Disable unlocking of LUKS devices.</p> <h2>DAEMON OPTIONS</h2>
<p><b>-a, --automount</b></p>
<p>Enable automounting new devices (default).</p>
<p><b>-A, --no-automount</b></p>
<p>Disable automounting new devices.</p>
<p><b>-n, --notify</b></p>
<p>Enable pop-up notifications (default).</p>
<p><b>-N, --no-notify</b></p>
<p>Disable pop-up notifications.</p>
<p><b>-t, --tray</b></p>
<p>Show tray icon.</p>
<p><b>-s, --smart-tray</b></p>
<p>Show tray icon that automatically hides when there is no action available.</p>
<p><b>-T, --no-tray</b></p>
<p>Disable tray icon (default).</p>
<p><b>-f PROGRAM, --file-manager=PROGRAM</b></p>
<p>Set program to open mounted directories. Default is 'xdg-open'. Pass an empty string to disable this feature.</p>
<p><b>-F, --no-file-manager</b></p>
<p>Disable browsing.</p>
<p><b>--terminal=PROGRAM</b></p>
<p>Set terminal command line to open mounted directories. Default is none! Pass an empty string to disable this feature.</p>
<p><b>--no-terminal</b></p>
<p>Disable terminal action.</p>
<p><b>--appindicator</b></p>
<p>Use AppIndicator3 for the status icon. Use this on Ubuntu/Unity if no icon is shown.</p>
<p><b>--no-appindicator</b></p>
<p>Use Gtk.StatusIcon for the status icon (default).</p>
<p><b>--password-cache MINUTES</b></p>
<p>Cache passwords for LUKS partitions and set the timeout.</p>
<p><b>--no-password-cache</b></p>
<p>Never cache passwords (default).</p>
<p><b>--event-hook COMMAND</b></p>
<p>Command to execute on device events. Command string be formatted using the event name and the list of device attributes (see below), e.g.:</p> <pre>--event-hook &quot;zenity --info --text '{event}: {device_presentation}'&quot;</pre> <p><b>--no-event-hook</b></p>
<p>No notify command (default).</p> <h2>MOUNT OPTIONS</h2>
<p><b>-a, --all</b></p>
<p>Mount all handled devices.</p>
<p><b>-r, --recursive</b></p>
<p>Recursively mount cleartext partitions after unlocking a LUKS device. This will happen by default when running the udiskie daemon.</p>
<p><b>-R, --no-recursive</b></p>
<p>Disable recursive mounting (default).</p>
<p><b>-o OPTIONS, --options=OPTIONS</b></p>
<p>Set mount options.</p> <h2>UNMOUNT OPTIONS</h2>
<p><b>-a, --all</b></p>
<p>Unmount all handled devices.</p>
<p><b>-d, --detach</b></p>
<p>Detach drive by e.g. powering down its physical port.</p>
<p><b>-D, --no-detach</b></p>
<p>Don’t detach drive (default).</p>
<p><b>-e, --eject</b></p>
<p>Eject media from the drive, e.g CDROM.</p>
<p><b>-E, --no-eject</b></p>
<p>Don’t eject media (default).</p>
<p><b>-f, --force</b></p>
<p>Force removal (recursive unmounting).</p>
<p><b>-F, --no-force</b></p>
<p>Don’t force removal (default).</p>
<p><b>-l, --lock</b></p>
<p>Lock device after unmounting (default).</p>
<p><b>-L, --no-lock</b></p>
<p>Don’t lock device.</p> <h2>EXAMPLE USAGE</h2>
<p>Start <b>udiskie</b> in <i>~/.xinitrc</i>:</p>
 <pre>udiskie &amp;</pre> <p>Unmount media and power down USB device:</p>
 <pre>udiskie-umount --detach /media/Sticky</pre> <p>Mount all media:</p>
 <pre>udiskie-mount -a</pre> <p>Mount <i>/dev/sdb1</i>:</p>
 <pre>udiskie-mount /dev/sdb1</pre> <h2>CONFIGURATION</h2>
<p>The file <i>.config/udiskie/config.yml</i> can be used to configure defaults for command line parameters and customize further settings. The actual path may differ depending on <i>$XDG_CONFIG_HOME</i>. The file format is YAML, see https://en.wikipedia.org/wiki/YAML. If you don’t want to install PyYAML, it is possible to use an equivalent JSON file with the name <i>config.json</i> instead.</p>
 <pre># This is an example (nonsense) configuration file for udiskie.
program_options:
  # Configure defaults for command line options
  tray:             auto    # [bool] Enable the tray icon. &quot;auto&quot;
                            # means auto-hide the tray icon when
                            # there are no handled devices.
  menu:             flat    # [&quot;flat&quot; | &quot;nested&quot;] Set the
                            # systray menu behaviour.
  automount:        false   # [bool] Enable automatic mounting.
  notify:           true    # [bool] Enable notifications.
  password_cache:   30      # [int] Password cache in minutes. Caching is
                            # disabled by default. It can be disabled
                            # explicitly by setting it to false
  file_manager:     xdg-open
    # [string] Set program to open directories. It will be invoked
    # with the folder path as its last command line argument.
  terminal:         'termite -d'
    # [string] Set terminal command line to open directories. It will be
    # invoked with the folder path as its last command line argument.
  password_prompt: [&quot;gnome-keyring-query&quot;, &quot;get&quot;, &quot;{id_uuid}&quot;]
    # [string|list] Set command to retrieve passwords. If specified
    # as a list it defines the ARGV array for the program call. If
    # specified as a string, it will be expanded in a shell-like
    # manner. Each string will be formatted using `str.format`. For a
    # list of device attributes, see below. The two special string values
    # &quot;builtin:gui&quot; and &quot;builtin:tty&quot; signify to use udiskie's
    # builtin password prompt.
  event_hook: &quot;zenity --info --text '{event}: {device_presentation}'&quot;
    # [string|list] Set command to be executed on any device event.
    # This is specified like `password_prompt`.
device_config:
  # List of device option rules. Each item can match any combination of device
  # attributes. Additionally, it defines the resulting action (see below).
  # Any rule can contain multiple filters (AND) and multiple actions.
  # Only the first matching rule that defines a given action is used.
  # The rules defined here are simply prepended to the builtin device rules,
  # so that it is possible to completely overwrite the defaults by specifying
  # a catch-all rule (i.e. a rule without device attributes).
  # Filter rules can be passed a list of values, in which case the rule is matched
  # if the attribute matches any of the values in the list.
- device_file: /dev/dm-5    # [filter]
  ignore:      false        # [action] never ignore this device
- id_uuid:                  # [filter] match by device UUID
  - 9d53-13ba               # This rule matches on either of these uids
  - 8675-309a
  options: [noexec, nodev]  # [action] mount options can be given as list
  ignore:  false            # [action] never ignore this device (even if fs=FAT)
  automount: false          # [action] do not automount this device
- id_type: vfat             # [filter] match file system type
  ignore:  true             # [action] ignore all FAT devices
- id_type: ntfs             # [filter] (optional)
  skip: true                # [action] skip all further (even builtin) rules
                            # for all matched devices, and resolve action result
                            # on parent device
- ignore:    true           # never mount/unmount or even show this in the GUI
  automount: false          # show but do not automount this device
  options: []               # additional options to be passed when mounting
- id_uuid: ...              # [filter] match device by UUID
  keyfile: /path/to/keyfile # [action] use keyfile to unlock a luks encrypted
                            # device, bypassing the password prompt
mount_options:              # [deprecated] do not use
ignore_device:              # [deprecated] do not use
notifications:
  # Customize which notifications are shown for how long. Possible
  # values are:
  #   positive number         timeout in seconds
  #   false                   disable
  #   -1                      use the libnotify default timeout
  timeout:          1.5     # set the default for all notifications
  # Specify only if you want to overwrite the default:
  device_mounted:   5       # mount notification
  device_unmounted: false   # unmount notification
  device_added:     false   # device has appeared
  device_removed:   false   # device has disappeared
  device_unlocked:  -1      # encrypted device was unlocked
  device_locked:    -1      # encrypted device was locked
  job_failed:       -1      # mount/unlock/.. has failed
quickmenu_actions: [mount, unmount, unlock, terminal, detach, delete]
  # List of actions to be shown in the quickmenu or the special value 'all'.
  # The quickmenu is shown on left-click if using flat menu type.
notification_actions:
  # Define which actions should be shown on notifications. Note that there
  # are currently only a limited set of actions available for each
  # notification. Events that are not explicitly specified show the default
  # set of actions. Specify an empty list if you don't want to see any
  # notification for the specified event:
  device_mounted:   [browse]
  device_added:     [mount]
icon_names:
  # Customize the icon set used by the tray widget. Each entry
  # specifies a list of icon names. The first installed icon from
  # that list will be used.
  media:   [drive-removable-media, media-optical]
  browse:  [document-open, folder-open]
  terminal: [terminal, terminator, xfce-terminal]
  mount:   [udiskie-mount]
  unmount: [udiskie-unmount]
  unlock:  [udiskie-unlock]
  lock:    [udiskie-lock]
  eject:   [udiskie-eject, media-eject]
  detach:  [udiskie-detach]
  delete:  [udiskie-eject]
  quit:    [application-exit]</pre> <p>All keys are optional. Reasonable defaults are used if you leave them unspecified.</p> <h2>DEVICE ATTRIBUTES</h2>
<p>Some of the config entries make use of Device attributes. The following list of attributes is currently available, but there is no guarantee that they will remain available:</p>
 <pre>Attribute               Hint/Example</pre>  <pre>is_drive
is_block
is_partition_table
is_partition
is_filesystem
is_luks
is_loop
is_toplevel
is_detachable
is_ejectable
has_media
device_file             block device path, e.g. &quot;/dev/sdb1&quot;
device_presentation     display string, e.g. &quot;/dev/sdb1&quot;
device_size             block device size
device_id               unique, persistent device identifier
id_usage                E.g. &quot;filesystem&quot; or &quot;crypto&quot;
is_crypto
is_ignored
id_type                 E.g. &quot;ext4&quot; or &quot;crypto_LUKS&quot;
id_label                device label
id_uuid                 device UUID
is_luks_cleartext
is_external             udisks flag HintSystem=false
is_systeminternal       udisks flag HintSystem=true
is_mounted
mount_paths             list of mount paths
mount_path              any mount path
is_unlocked
in_use                  device or any of its children mounted
should_automount
ui_label
loop_file               file backing the loop device
setup_by_uid            user that setup the loop device
autoclear               automatically delete loop device after use
symlinks
drive_model
drive_vendor
drive_label
ui_device_label
ui_device_presentation
ui_id_label
ui_id_uuid</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-udisks/">udisks</a></b>(1)</p>
<p>https://www.freedesktop.org/wiki/Software/udisks/</p> <h2>CONTACT</h2>
<p>You can use the github issues to report any issues you encounter, ask general questions or suggest new features. If you don’t have or like github, you can contact me by email:</p>
<p>https://github.com/coldfix/udiskie/issues</p>
<p>thomas@coldfix.de</p>
