---
title: "pwupdd(8)"
name: "pwupdd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pwupdd/"
description: "pwupdd, pwupdd.service, pwupdd.socket – update passwd and shadow entries"
---

<p>pwupdd, pwupdd.service, pwupdd.socket – update passwd and shadow entries</p> <h2>SYNOPSIS</h2>
<p>pwupdd.service</p><p>pwupdd.socket</p><p>/usr/libexec/pwupdd [OPTIONS...]</p><h2>DESCRIPTION</h2>
<p><b>pwupdd</b> is an <b><a href="/docs/linux/man/8-inetd/">inetd</a></b>(8) style socket-activated service. A new instance of the daemon is started for every incoming request.</p>
<p>It exposes a Varlink interface to allow authorized users to modify their own account data, including passwords, login shells, and GECOS field information. Authentication is handled via <b><a href="/docs/linux/man/8-pam/">PAM</a></b>(8). Additionally, the root user can utilize specific methods to update any /etc/passwd or /etc/shadow entry.</p> <h2>OPTIONS</h2>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debug mode.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Enable verbose logging.</p>
<p><b>-?</b>, <b>--help</b></p>
<p>Give the help list.</p>
<p><b>--version</b></p>
<p>Print program version.</p> <h2>VARLINK INTERFACES</h2>
<p>The service exposes the following methods via Varlink:</p>
<p><b>Chauthtok</b></p>
<p>Changes the password for a provided user. Authentication is performed via PAM using the configuration pwupd-passwd. This method may be called by the root user or the user owning the record.</p>
<p><b>Chfn</b></p>
<p>Changes the finger (GECOS) information of a user. Authentication is performed via PAM using the configuration pwupd-chfn. This method may be called by the root user or the user owning the record.</p>
<p><b>Chsh</b></p>
<p>Changes the login shell of an account. Authentication is performed via PAM using the configuration pwupd-chsh. This method may be called by the root user or the user owning the record.</p>
<p><b>UpdatePasswdShadow</b></p>
<p>Updates the passwd and shadow entry of a specified user. <b>Only root is allowed to call this method.</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8)</p>
