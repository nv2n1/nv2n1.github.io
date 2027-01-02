---
title: "sqop-change-key-password(1)"
name: "sqop-change-key-password"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sqop-change-key-password/"
description: "sqop-change-key-password – Updates a key's password"
---

<p>sqop-change-key-password – Updates a key's password</p> <h2>SYNOPSIS</h2>
<pre><code>sqop change-key-password [--no-armor] [--new-key-password] [--old-key-password] [--debug] [-h|--help]</code></pre><h2>DESCRIPTION</h2>
<p>Updates a key's password.</p>
<p>The output will be the same set of OpenPGP Transferable Secret Keys as the input, but with all secret key material locked according to the password indicated by the `--new-key-password` option (or, with no password at all, if `--new-key-password` is absent). Note that `--old-key-password` can be supplied multiple times, and each supplied password will be tried as a means to unlock any locked key material encountered. It will normalize a Transferable Secret Key to use a single password even if it originally had distinct passwords locking each of the subkeys.</p>
<p>If any secret key packet is locked but cannot be unlocked with any of the supplied `--old-key-password` arguments, this subcommand should fail with `KEY_IS_PROTECTED`.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-armor</b></dt> 
<dd>Don't ASCII-armor output</dd> 
<dt><b>--new-key-password</b> <i>&lt;NEW_KEY_PASSWORD&gt;</i></dt> 
<dd>The new password to lock the key with, or just unlock the key if the option is absent</dd> 
<dt><b>--old-key-password</b> <i>&lt;OLD_KEY_PASSWORD&gt;</i></dt> 
<dd>Unlock the keys with these passwords</dd> 
<dt><b>--debug</b></dt> 
<dd>Emit verbose output for debugging</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help (see a summary with '-h')</dd>
</dl>
