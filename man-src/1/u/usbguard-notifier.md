---
title: "usbguard-notifier(1)"
name: "usbguard-notifier"
section: "1"
letter: "u"
url: "/docs/linux/man/1-usbguard-notifier/"
description: "usbguard-notifier – provides user-friendly notifications for USBGuard"
---

<p>usbguard-notifier – provides user-friendly notifications for USBGuard</p> <h2>SYNOPSIS</h2>
<pre><code>usbguard-notifier [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>USBGuard Notifier is a software framework mainly for detecting usbguard policy modifications as well as device presence changes. The purpose of this project is to create user-friendly notifications in form of quick pop-up messages.</p> <h2>OPTIONS</h2>
<p><b>-w, --wait</b></p>
<p>Wait until an active IPC connection is estabilished.</p>
<p><b>-d, --debug</b></p>
<p>Enable debug mode.</p>
<p><b>-h, --help</b></p>
<p>Show help.</p> <h2>HOW TO START</h2>
<p>In order to make usbguard-notifier work properly, you will need to perform certain actions:</p>

<p>1.Each user who wants to run usbguard-notifier service needs to have sufficient IPC privileges to connect to the usbguard IPC interface. To allow a specific user to listen to the device signals you can use the following command:</p>
<p><b>$ sudo usbguard add-user</b> <i>USER</i> <b>-d listen</b></p>
<p>Or you can allow a group of users:</p>

<p><b>$ sudo usbguard add-user -g</b> <i>GROUP</i> <b>-d listen</b></p> 
<p>2.Now, you need a running usbguard-daemon instance to connect to. Start the usbguard service or restart it if it is already running.</p>

<p>3.After configuring IPC privileges and starting up the usbguard-daemon, the user can now start the usbguard-notifier service:</p>
<p><b>$ systemctl start --user usbguard-notifier.service</b></p>
<p>Optionally, the user can enable the usbguard-notifier service to start automatically after the login:</p>

<p><b>$ systemctl enable --user usbguard-notifier.service</b></p> <p>The usbguard-notifier should now be running. Anytime a USB device gets inserted/ejected or allowed/blocked a message will pop up in the user’s graphical interface.</p> <h2>SEE ALSO</h2>
<p>usbguard-notifier-cli(1), <a href="/docs/linux/man/1-usbguard/">usbguard</a>(1)</p> <h2>BUGS</h2>
<p>If you find a bug in this software or if you’d like to request a feature to be implemented, please file a ticket at https://github.com/Cropi/usbguard-notifier/issues/new.</p> <h2>AUTHOR</h2>
<p>USBGuard Notifier was written by Zoltán Fridrich and Attila Lakatos.</p> <h2>RESOURCES</h2>
<p>Main web site: https://usbguard.github.io/</p> <h2>COPYING</h2>
<p>License GPLv2+: GNU GPL version 2 or later http://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
