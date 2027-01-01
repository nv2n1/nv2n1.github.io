---
title: "ircd-mkpasswd(8)"
name: "ircd-mkpasswd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ircd-mkpasswd/"
description: "ircd-mkpasswd – generate password hashes for ircd"
---

<p>ircd-mkpasswd – generate password hashes for ircd</p> <h2>SYNOPSIS</h2>
<p>ircd-mkpasswd [-m|-d] [-l saltlength] [-s salt] [-p plaintext]</p><p>-m Generate an MD5 password</p><p>-d Generate a DES password</p><p>-l Specify a length for a random MD5 salt</p><p>-s Specify a salt, 2 alphanumeric characters for DES, up to 16 for MD5</p><p>-p Specify a plaintext password to use</p><p>Example: ircd-mkpasswd -m -s 3dr -p test</p><h2>DESCRIPTION</h2>
<p>ircd-mkpasswd generates SALT encrypted passwords for use in ircd.conf</p>
