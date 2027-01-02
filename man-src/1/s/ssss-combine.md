---
title: "ssss-combine(1)"
name: "ssss-combine"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssss-combine/"
description: "ssss – Split and Combine Secrets using Shamir's Secret Sharing Scheme."
---

<p>ssss – Split and Combine Secrets using Shamir's Secret Sharing Scheme.</p> <h2>SYNOPSIS</h2>
<p>ssss-split -t threshold -n shares [-w token] [-s level] [-x] [-q] [-Q] [-D] [-v]</p><p>ssss-combine -t threshold [-x] [-q] [-Q] [-D] [-v]</p><h2>DESCRIPTION</h2>
<p>ssss is an implementation of Shamir's Secret Sharing Scheme. The program suite does both: the generation of shares for a known secret, and the reconstruction of a secret using user-provided shares.</p> <h2>COMMANDS</h2>
<p><b>ssss-split</b>: prompt the user for a secret and generate a set of corresponding shares.</p>
<p><b>ssss-combine</b>: read in a set of shares and reconstruct the secret.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t </b><i>threshold</i><b></b></dt> 
<dd>Specify the number of shares necessary to reconstruct the secret.</dd> 
<dt><b>-n </b><i>shares</i><b></b></dt> 
<dd>Specify the number of shares to be generated.</dd> 
<dt><b>-w </b><i>token</i><b></b></dt> 
<dd>Text token to name shares in order to avoid confusion in case one utilizes secret sharing to protect several independent secrets. The generated shares are prefixed by these tokens.</dd> 
<dt><b>-s </b><i>level</i><b></b></dt> 
<dd>Enforce the scheme's security level (in bits). This option implies an upper bound for the length of the shared secret (shorter secrets are padded). Only multiples of 8 in the range from 8 to 1024 are allowed. If this option is omitted (or the value given is 0) the security level is chosen automatically depending on the secret's length. The security level directly determines the length of the shares.</dd> 
<dt><b>-x</b></dt> 
<dd>Hex mode: use hexadecimal digits in place of ASCII characters for I/O. This is useful if one wants to protect binary data, like block cipher keys.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode: disable all unnecessary output. Useful in scripts.</dd> 
<dt><b>-Q</b></dt> 
<dd>Extra quiet mode: like <b>-q</b>, but also suppress warnings.</dd> 
<dt><b>-D</b></dt> 
<dd>Disable the diffusion layer added in version 0.2. This option is needed when shares are combined that where generated with ssss version 0.1.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version information.</dd>
</dl> <h2>EXAMPLE</h2>
<p>In case you want to protect your login password with a set of ten shares in such a way that any three of them can reconstruct the password, you simply run the command</p>
<p>ssss-split -t 3 -n 10 -w passwd</p>
<p>To reconstruct the password pass three of the generated shares (in any order) to</p>
<p>ssss-combine -t 3</p> <h2>NOTES</h2>
<p>To protect a secret larger than 1024 bits a hybrid technique has to be applied: encrypt the secret with a block cipher and apply secret sharing to just the key. Among others openssl and gpg can do the encryption part:</p>
<p>openssl bf -e &lt; file.plain &gt; file.encrypted</p>
<p>gpg -c &lt; file.plain &gt; file.encrypted</p> <h2>SECURITY</h2>
<p><b>ssss</b> tries to lock its virtual address space into RAM for privacy reasons. But this may fail for two reasons: either the current uid doesn't permit page locking, or the RLIMIT_MEMLOCK is set too low. After printing a warning message <b>ssss</b> will run even without obtaining the desired mlock.</p> <h2>AUTHOR</h2>
<p>This software (v0.5) was written in 2006 by B. Poettering (ssss AT point-at-infinity.org). Find the newest version of ssss on the project's homepage: <b>http://point-at-infinity.org/ssss/</b>.</p> <h2>FURTHER READING</h2>
<p><b>http://en.wikipedia.org/wiki/Secret_sharing</b></p>
