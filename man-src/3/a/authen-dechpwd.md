---
title: "Authen::DecHpwd(3)"
name: "authen-dechpwd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-authen-dechpwd/"
description: "Authen::DecHpwd – DEC VMS password hashing"
---

<p>Authen::DecHpwd – DEC VMS password hashing</p> <h2>SYNOPSIS</h2>
<pre><code>        use Authen::DecHpwd qw(
                UAI_C_AD_II UAI_C_PURDY UAI_C_PURDY_V UAI_C_PURDY_S
                lgi_hpwd
        );
        $hash = lgi_hpwd("JRANDOM", "PASSWORD", UAI_C_PURDY_S, 1234);
        use Authen::DecHpwd qw(vms_username vms_password);
        $username = vms_username($username);
        $password = vms_password($password);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the &quot;SYS$HASH_PASSWORD&quot; password hashing function from VMS (also known as &quot;LGI$HPWD&quot;), and some associated VMS username and password handling functions.</p>
<p>The password hashing function is implemented in XS, with a hideously slow pure Perl backup version for systems that can't handle XS.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>UAI_C_AD_II</dt> 
 
<dt>UAI_C_PURDY</dt> 
 
<dt>UAI_C_PURDY_V</dt> 
 
<dt>UAI_C_PURDY_S</dt> 
<dd>These constants are used to identify the four password hashing algorithms used by VMS. They are the &quot;UAI$C_&quot; constants in VMS. <p>&quot;UAI_C_AD_II&quot; refers to a 32-bit CRC algorithm. The CRC polynomial used is the IEEE CRC-32 polynomial, as used in Ethernet, and in this context is known as &quot;AUTODIN-II&quot;. The hash is merely the CRC of the password.</p> <p>&quot;UAI_C_PURDY&quot;, &quot;UAI_C_PURDY_V&quot;, and &quot;UAI_C_PURDY_S&quot; refer to successive refinements of an algorithm based on Purdy polynomials. All of these algorithms use the salt and username parameters as salt, use the whole password, and return an eight-byte (64-bit) hash. The main part of the algorithm, the Purdy polynomial, is identical in all three. They differ in the pre-hashing, particularly in the treatment of the username parameter.</p> <p>In &quot;UAI_C_PURDY&quot; the username is truncated or space-padded to 12 characters before being hashed in. &quot;UAI_C_PURDY_V&quot; accepts a variable-length username. &quot;UAI_C_PURDY_S&quot; accepts a variable-length username and also includes the password length in the hash. &quot;UAI_C_PURDY_S&quot; also does some extra bit rotations when hashing in the username and password strings, in order to avoid aliasing.</p> </dd> 
<dt>lgi_hpwd(USERNAME, PASSWORD, ALGORITHM, SALT)</dt> 
<dd>This is the &quot;SYS$HASH_PASSWORD&quot; function from VMS (also known as &quot;LGI$HPWD&quot;), but with the parameters in a different order. It hashes the PASSWORD string in a manner determined by the other parameters, and returns the hash as a string of bytes. <p>ALGORITHM determines which hashing algorithm will be used. It must be the value of one of the algorithm constants supplied by this module (see above).</p> <p>SALT must be an integer in the range [0, 2^16). It modifies the hashing so that the same password does not always produce the same hash.</p> <p>USERNAME is a string that is used as more salt. In VMS it is the username of the account to which the password controls access.</p> <p>VMS usernames and passwords are constrained in character set and length, and are case-insensitive. This function does not enforce these restrictions, nor perform canonicalisation. If restrictions and canonicalisation are desired then they must be applied separately. The functions &quot;vms_username&quot; and &quot;vms_password&quot; described below may be useful.</p> </dd> 
<dt>vms_username(USERNAME)</dt> 
<dd>Checks whether the USERNAME string matches VMS username syntax, and canonicalises it. VMS username syntax is 1 to 31 characters from case-insensitive alphanumerics, &quot;<b>_</b>&quot;, and &quot;<b>$</b>&quot;. If the string has correct username syntax then the username is returned in canonical form (uppercase). If the string is not a username then &quot;undef&quot; is returned.</dd> 
<dt>vms_password(PASSWORD)</dt> 
<dd>Checks whether the PASSWORD string is an acceptable VMS password, and canonicalises it. VMS password syntax is 1 to 32 characters from case-insensitive alphanumerics, &quot;<b>_</b>&quot;, and &quot;<b>$</b>&quot;. If the string is an acceptable password then the password is returned in canonical form (uppercase). If the string is not an acceptable password then &quot;undef&quot; is returned.</dd>
</dl> <h2>SEE ALSO</h2>
<p>VMS::User</p> <h2>AUTHOR</h2>
<p>The original C implementation of &quot;LGI$HPWD&quot; was written by Shawn Clifford. The code has since been developed by Davide Casale, Mario Ambrogetti, Terence Lee, Jean-loup Gailly, Solar Designer, and Andrew Main (Zefram).</p>
<p>Mike McCauley &lt;mikem@open.com.au&gt; created the first version of &quot;Authen::DecHpwd&quot;, establishing the Perl interface. This was based on Shawn Clifford's code without the later developments.</p>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt; created a new &quot;Authen::DecHpwd&quot; based on the more developed C code presently used, and added ancillary functions.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Jean-loup Gailly &lt;http://gailly.net&gt;</p>
<p>Based in part on code from John the Ripper, Copyright (C) 1996-2002 Solar Designer</p>
<p>Copyright (C) 2006, 2007, 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
