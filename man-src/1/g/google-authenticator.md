---
title: "google-authenticator(1)"
name: "google-authenticator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-google-authenticator/"
description: "google-authenticator – initialize one-time passcodes for the current user"
---

<p>google-authenticator – initialize one-time passcodes for the current user</p> <h2>SYNOPSIS</h2>
<p>google-authenticator [options]</p><p>If no option is provided on the command line, google-authenticator(1) will ask interactively the user for the more important options.</p><h2>DESCRIPTION</h2>
<p>The google-authenticator(1) command creates a new secret key in the current user's home directory. By default, this secret key and all settings will be stored in ~/.google_authenticator<i>.</i></p>
<p>If the system supports the libqrencode<i> library, a QRCode will</i> <i>be shown, that can be scanned using the Android Google Authenticator</i> <i>application.</i> <i>If the system does not have this library, google-authenticator(1)</i> <i>outputs an URL that can be followed using a web browser.</i> <i>Alternatively, the alphanumeric secret key is also outputted and thus can</i> <i>be manually entered into the Android Google Authenticator application.</i></p>
<p>In either case, after the key has been added, the verification value should be checked. To do that, the user must click-and-hold the added entry on its Android system until the context menu shows. Then, the user checks that the displayed key's verification value matches the one provided by google-authenticator(1). Please note that this feature might not be available in all builds of the Android application.</p>
<p>Each time the user logs into the system, he will now be prompted for the TOTP code (time based one-time-password) or HOTP (counter-based one-time-password), depending on options given to google-authenticator(1), after having entered its normal user id and its normal UNIX account password.</p> <h2>OPTIONS</h2>
<p>The main option consists of choosing the authentication token type: either time based or counter-based.</p>
<dl> 
<dt><b>-c, --counter-based</b></dt> 
<dd>Set up counter-based verification.</dd>
</dl>

<dl> 
<dt><b>-t, --time-based</b></dt> 
<dd>Set up time-based verification.</dd>
</dl>

<p>From this choice depends the available options.</p> <h3>Counter-based specific options</h3>
<p>Those settings are only relevant for counter-based one-time-password (HOTP):</p>
<dl> 
<dt><b>-w, --window-size=<i>W</i></b></dt> 
<dd>Set window of concurrently valid codes.</dd>
</dl> <p>By default, three tokens are valid at any one time. This accounts for generated-but-not-used tokens and failed login attempts. In order to decrease the likelihood of synchronization problems, this window can be increased from its default size of 3.</p>
<p>The window size must be between 1 and 21.</p> <dl> 
<dt><b>-W, --minimal-window</b></dt> 
<dd>Disable window of concurrently valid codes.</dd>
</dl>
 <h3>Time-based specific options</h3>
<p>Those settings are only relevant for time-based one-time-password (TOTP):</p>
<dl> 
<dt><b>-D, --allow-reuse, -d, --disallow-reuse</b></dt> 
<dd>(Dis)allow multiple uses of the same authentication token.</dd>
</dl> <p>This restricts the user to one login about every 30 seconds, but it increases the chances to notice or even prevent man-in-the-middle attacks.</p> <dl> 
<dt><b>-w, --window-size=<i>W</i></b></dt> 
<dd>Set window of concurrently valid codes.</dd>
</dl> <p>By default, a new token is generated every 30 seconds by the mobile application. In order to compensate for possible time-skew between the client and the server, an extra token before and after the current time is allowed. This allows for a time skew of up to 30 seconds between authentication server and client.</p>
<p>For example, if problems with poor time synchronization are experienced, the window can be increased from its default size of 3 permitted codes (one previous code, the current code, the next code) to 17 permitted codes (the 8 previous codes, the current code, and the 8 next codes). This will permit for a time skew of up to 4 minutes between client and server.</p>
<p>The window size must be between 1 and 21.</p> <dl> 
<dt><b>-W, --minimal-window</b></dt> 
<dd>Disable window of concurrently valid codes.</dd>
</dl>

<dl> 
<dt><b>-S, --step-size=<i>S</i></b></dt> 
<dd>Set interval between token refreshes to <i>S</i> seconds.</dd>
</dl> <p>By default, time-based tokens are generated every 30 seconds. A non-standard value can be configured in case a different time-step value must be used.</p>
<p>The time interval must be between 1 and 60 seconds.</p> <h3>General options</h3>
<dl> 
<dt><b>-s, --secret=<i>FILE</i></b></dt> 
<dd>Specify a non-standard file location for the secret key and settings.</dd>
</dl>

<dl> 
<dt><b>-f, --force</b></dt> 
<dd>Write secret key and settings without first confirming with user.</dd>
</dl>

<dl> 
<dt><b>-l, --label=<i>LABEL</i></b></dt> 
<dd>Override the default label in otpauth://<i> URL.</i></dd>
</dl>

<dl> 
<dt><b>-i, --issuer=<i>ISSUER</i></b></dt> 
<dd>Override the default issuer in otpauth://<i> URL.</i></dd>
</dl>

<dl> 
<dt><b>-Q, --qr-mode=<i>none|ansi|utf8</i></b></dt> 
<dd>QRCode output mode.</dd>
</dl> <p>Suppress the QRCode output (<i>none</i>), or output QRCode using either ANSI colors (<i>ansi</i>), or Unicode block elements (<i>utf8</i>).</p>
<p>Unicode block elements makes the QRCode much smaller, which is often easier to scan. Unfortunately, many terminal emulators do not display these Unicode characters properly.</p> <dl> 
<dt><b>-r, --rate-limit=<i>N</i>, -R, --rate-time=<i>M</i>, -u, --no-rate-limit</b></dt> 
<dd>Disable rate-limiting, or limit logins to N per every M seconds.</dd>
</dl> <p>If the system isn't hardened against brute-force login attempts, rate-limiting can be enabled for the authentication module: no more than <i>N</i> login attempts every <i>M</i> seconds.</p>
<p>The rate limit must be between 1 and 10 attempts. The rate time must be between 15 and 600 seconds.</p> <dl> 
<dt><b>-e, --emergency-codes=<i>N</i></b></dt> 
<dd>Generate <i>N</i> emergency codes.</dd>
</dl> <p>A maximum of 10 emergency codes can be generated.</p> <dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Quiet mode.</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print the help message.</dd>
</dl>
 <h2>SEE ALSO</h2>
<p>The Google Authenticator source code and all documentation may be downloaded from &lt;https://github.com/google/google-authenticator-libpam&gt;.</p>
