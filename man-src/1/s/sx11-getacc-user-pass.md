---
title: "sx11-getacc-user-pass(1)"
name: "sx11-getacc-user-pass"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sx11-getacc-user-pass/"
description: "sphinx-x11 – simple script interpreter for integrating password managers with X11"
---

<p>sphinx-x11 – simple script interpreter for integrating password managers with X11</p> <h2>DESCRIPTION</h2>
<p>sphinx-x11(1) is a simple “script” language interpreter that integrates the SPHINX CLI with X11.</p> <h2>SPHINX-SCRIPT PARAMETERS</h2>
<p>All sphinx-x11(1) scripts expect a username and a hostname as the first and second parameter respectively.</p> <h2>VOCABULARY</h2>
<ul> <li>type &quot;text...&quot;: Types the given text into the currently focused X11 window</li> <li>wait-for-click: Waits until the user clicks anywhere</li> <li>user: Types the username (usually given as the first parameter to the sphinx script) into the currently focused X11 window</li> <li>host: Types the hostname (usually given as the second script parameter) into the currently focused X11 window</li> <li>pwd: Gets a password via getpwd(1) and sphinx(1), then types it into the currently focused X11 window</li> <li>otp: Calculates the current Time-based One-Time Password (TOTP) pin code using an OTP secret stored in sphinx(1) using getpwd(1), then types it into the currently focused X11 window.</li> <li>tab: Types a tab character into the currently focused X11 window, often moving between form fields.</li> <li>enter: Sends an Enter key press into the focused X11 window, usually submitting a form</li> <li>gethost: Waits for a left mouse click on a browser window, copies the URL from the address bar, extracts the hostname, and stores it in the internal $host variable for use with host or pwd defined above.</li> <li>getuser: Runs sphinx list $host. If multiple users are found, it presents them in a dmenu widget. If/when one user is found/selected, it is set as an internal $user variable which can then be used with user or pwd defined above.</li>
</ul>
<p>Any lines not consisting of these tokens are simply ignored.</p> <h2>OTP SUPPORT</h2>
<p>In this implementation, a TOTP value is stored with a username prefixed by otp:// so that a regular username can co-exist with its TOTP secret in SPHINX.</p>
<p>For example, in a common two-factor authentication (2FA) login, the first pwd operation might use joe as the username, and the TOTP value would be retrieved with otp://joe as the username, which allows for seamless 2FA login.</p> <h2>DEFAULT SCRIPTS</h2>
<p>sphinx-x11(1) ships with five default scripts. On Debian-based systems, these use a sx11- prefix instead of the .sphinx extension.</p>
<ul> <li><b>pass.sphinx </b>: Gets a password using sphinx(1), types it, and submits it.</li> <li><b>user-pass.sphinx </b>: Gets a password using sphinx(1), types the username, and then submits it.</li> <li><b>user-pass-otp.sphinx </b>: Gets a password, and a TOTP pin code using sphinx(1), types the username, the password, then submits the form, and finally enters the TOTP pin and submits again.</li> <li><b>otp.sphinx </b>: Gets a TOTP pin using sphinx(1) and types and submits it.</li> <li><b>getacc-user-pass.sphinx</b>: Waits for a click on a browser window, from which it gets the target host. It uses this together with sphinx list to lists users associated with the host. Then, it waits for another click in the username input field of a login form, gets a password using sphinx(1), types the username, password, and submits. This script is convenient but carries phishing risks if a malicious site manipulates the clipboard. Use this script very carefully. At the moment, this security problem is not fixed since there is no simple way to get the current tab’s URL from a browser securely via a web extension.</li>
</ul>
<p>All of these scripts wait for user interaction before retrieving passwords (and/or TOTP tokens) and entering them, navigating with tab and enter. You are welcome to contribute adapted sphinx scripts for websites that have other login semantics.</p> <h2>EXAMPLE</h2>
<p>The following example demonstrates the user-pass-otp.sphinx script:</p>
<dl> 
 
<dd> <pre>#!sphinx-x11
wait-for-click
user
tab
pwd
tab
enter
wait-for-click
otp
enter
    </pre> </dd>
</dl>
<p><b>Explanation:</b></p>
<ul> <li>Line 1: Specifies sphinx-x11(1) as the script interpreter.</li> <li>Line 3: Waits for the user to click.</li> <li>Line 4: Types the username (first script parameter).</li> <li>Line 5: Sends a tab key to move to the next form field.</li> <li>Line 6: Retrieves and types the password for the specified user and host (second script parameter).</li> <li>Line 7: Sends another tab key to move focus.</li> <li>Line 8: Presses enter to submit the form.</li> <li>Line 9: Waits for the user to click in the TOTP input field of the next form.</li> <li>Line 10: Retrieves the TOTP value via pwdsphinx/getpwd and types it.</li> <li>Line 11: Presses enter to submit the TOTP form.</li>
</ul> <h2>REPORTING BUGS</h2>
<p>https://github.com/stef/pwdsphinx/issues/</p> <h2>AUTHOR</h2>
<p>Written by Stefan Marsiske.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2023 Stefan Marsiske. License GPLv3+: GNU GPL version 3 or later https://gnu.org/licenses/gpl.html. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>sphinx(1), type-pwd(1), exec-on-click(1), getpwd(1)</p>
