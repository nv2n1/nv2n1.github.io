---

title: "colormgr(1)"
name: "colormgr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-colormgr/"
description: "colormgr – Color Manager Testing Tool"
---

<p>colormgr – Color Manager Testing Tool</p> <h2>SYNOPSIS</h2>
<pre><code>colormgr [--verbose] [--version]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>colormgr</b> command.</p>
<p><b>colormgr</b> allows an administrator to view and change color profile to device mappings.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (‘-’). A summary of options is included below.</p>
<p><b>--help</b></p>
<p>Show summary of options.</p> <h2>COMMANDS</h2>
<p>This program takes commands with a variable number of arguments.</p>
<p><b>create-device</b> <i>device_id</i> <i>scope</i></p>
<p>Create a device</p>
<p><b>create-profile</b> <i>profile_id</i> <i>scope</i></p>
<p>Create a profile</p>
<p><b>delete-device</b> <i>device</i></p>
<p>Deletes a device</p>
<p><b>delete-profile</b> <i>profile</i></p>
<p>Deletes a profile</p>
<p><b>device-add-profile</b> <i>device</i> <i>profile</i></p>
<p>Add a profile to a device that already exists</p>
<p><b>device-get-default-profile</b> <i>device</i></p>
<p>Gets the default profile for a device</p>
<p><b>device-get-profile-for-qualifier</b> <i>device</i> <i>qualifier</i></p>
<p>Returns all the profiles that match a qualifier</p>
<p><b>device-inhibit</b> <i>device</i> <i>timeout</i></p>
<p>Inhibits colour profiles for this device</p>
<p><b>device-make-profile-default</b> <i>device</i> <i>profile</i></p>
<p>Makes a profile default for a device</p>
<p><b>device-set-enabled</b></p>
<p>Enables or disables the device</p>
<p><b>device-set-kind</b> <i>device</i> <i>kind</i></p>
<p>Sets the device kind</p>
<p><b>device-set-model</b> <i>device</i> <i>model</i></p>
<p>Sets the device model</p>
<p><b>device-set-serial</b> <i>device</i> <i>serial</i></p>
<p>Sets the device serial</p>
<p><b>device-set-vendor</b> <i>device</i> <i>vendor</i></p>
<p>Sets the device vendor</p>
<p><b>find-device</b> <i>device_id</i></p>
<p>Find a device from the device ID</p>
<p><b>find-device-by-property</b> <i>key</i> <i>value</i></p>
<p>Find a device with a given property value</p>
<p><b>find-profile</b> <i>profile_id</i></p>
<p>Find a profile from the profile ID</p>
<p><b>find-profile-by-filename</b> <i>filename</i></p>
<p>Find a profile by filename</p>
<p><b>get-devices</b></p>
<p>Gets all the color managed devices</p>
<p><b>get-devices-by-kind</b> <i>kind</i></p>
<p>Gets all the color managed devices of a specific kind</p>
<p><b>get-profiles</b></p>
<p>Gets all the available color profiles</p>
<p><b>get-sensor-reading</b> <i>display_type</i></p>
<p>Gets a reading from a sensor</p>
<p><b>get-sensors</b></p>
<p>Gets all the available colour sensors</p>
<p><b>get-standard-space</b> <i>standard_space</i></p>
<p>Get a standard colourspace</p>
<p><b>import-profile</b> <i>filename</i></p>
<p>Copies an .icc file into the correct per-user directory and shows information about the imported profile.</p>
<p><b>profile-set-property</b> <i>profile</i> <i>name</i> <i>value</i></p>
<p>Sets extra properties on the profile</p>
<p><b>sensor-lock</b></p>
<p>Locks the colour sensor</p>
<p><b>sensor-set-options</b> <i>name</i> <i>value</i></p>
<p>Sets one or more sensor options</p> <h2>AUTHOR</h2>
<p>This manual page was written by Richard Hughes &lt;richard@hughsie.com&gt;.</p>
