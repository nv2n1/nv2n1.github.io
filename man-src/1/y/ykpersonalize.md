---

title: "ykpersonalize(1)"
name: "ykpersonalize"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ykpersonalize/"
description: "ykpersonalize – personalize YubiKey OTP tokens"
---

<p>ykpersonalize – personalize YubiKey OTP tokens</p> <h2>SYNOPSIS</h2>
<pre><code>ykpersonalize [-Nkey] [-1 | -2] [-sfile] [-ifile] [-fformat] [-axxx] [-cxxx] [-ooption] [-y] [-v] [-d] [-h] [-n] [-t] [-u] [-x] [-z] [-m] [-S] [-V] [-Dxxx_]</code></pre><h2>DESCRIPTION</h2>
<p>Set the AES key, user ID and other settings in a YubiKey. For the complete explanation of the meaning of all parameters, see the reference manual: YubiKey manual (https://www.yubico.com/wp-content/uploads/2015/03/YubiKeyManual_v3.4.pdf)</p> <h2>OPTIONS</h2>
<p><b>-Nkey</b></p>
<p>use the nth YubiKey found.</p>
<p><b>-1</b></p>
<p>change the first configuration. This is the default and is normally used for true OTP generation. In this configuration, the option flag <b>-oappend-cr</b> is set by default.</p>
<p><b>-2</b></p>
<p>change the second configuration. This is for YubiKey II only and is then normally used for static key generation. In this configuration, the option flags <b>-oappend-cr</b>, <b>-ostatic-ticket</b>, <b>-ostrong-pw1</b>, <b>-ostrong-pw2</b> and <b>-oman-update</b> are set by default.</p>
<p><b>-z</b></p>
<p>delete configuration in selected slot.</p>
<p><b>-s</b><i>file</i></p>
<p>save configuration to file instead of key (if file is -, send to stdout).</p>
<p><b>-i</b><i>file</i></p>
<p>read configuration from file (if file is -, read from stdin). Configuration import is only valid for the ycfg format.</p>
<p><b>-f</b><i>format</i></p>
<p>format to be used with <b>-s</b> and <b>-i</b>. Valid options are <b>ycfg</b> and <b>legacy</b>.</p>
<p><b>-a</b>[<i>xxx</i>]</p>
<p>the AES secret key as a 32 (or 40 for OATH-HOTP/HMAC CHAL-RESP) char hex value (not modhex) (none to prompt for key on stdin). If <b>-a</b> is not used a random key will be generated.</p>
<p><b>-c</b>[<i>xxx</i>]</p>
<p>a 12 char hex value (not modhex) to use as the access code for programming. NOTE: this does NOT SET the access code. That is done with <b>-oaccess</b><i>=</i>. If no argument is provided the code is prompted for on stdin.</p>
<p><b>-o</b><i>option</i></p>
<p>change configuration option. Possible option arguments are:</p><p><b>fixed</b>=<i>fffffffffff</i></p>
<p>The modhex <i>public identity</i> of the YubiKey, 0-32 characters long (encoding up to 16 bytes). It’s possible to give the identity in hex as well, just prepend the value with ’h:’. The fixed part is emitted before the OTP when the button on the YubiKey is pressed. It can be used as an identifier for the user, for example.</p>
<p><b>uid</b>[=<i>uuuuuu</i>]</p>
<p>The uid part of the generated OTP, also called <i>private identity</i>, in hex. Must be 12 characters long. The uid is 6 bytes of static data that is included (encrypted) in every OTP, and is used to validate that an OTP was in fact encrypted with the AES key shared between the YubiKey and the validation service. It cannot be used to identify the YubiKey as it is only readable to those that know the AES key. If no argument is provided the uid is prompted for on stdin.</p>
<p><b>access</b>[=<i>fffffffffff</i>]</p>
<p>New hex access code to set. Must be 12 characters long. If an access code is set, it will be required for subsequent reprogramming of the YubiKey. If no argument is provided code is prompted for on stdin.</p>
<p><b>oath-imf</b>=<i>xxx</i></p>
<p>Set OATH Initial Moving Factor. This is the initial counter value for the YubiKey. This should be a value between 0 and 1048560, evenly dividable by 16.</p>
<p><i>ticket-flag</i></p>
<p>Set/clear ticket flag, see the section <i>Ticket Flags</i>.</p>
<p><i>configuration-flag</i></p>
<p>Set/clear configuration flag, see the section <i>Configuration flags</i>.</p> <p><b>-y</b></p>
<p>always commit without prompting.</p>
<p><b>-d</b></p>
<p>dry-run, run without writing a YubiKey.</p>
<p><b>-v</b></p>
<p>be more verbose.</p>
<p><b>-h</b></p>
<p>display help.</p>
<p><b>-V</b></p>
<p>display version.</p> <h3>YubiKey Neo only</h3>
<p><b>-n</b> URI</p>
<p>program NFC NDEF URI.</p>
<p><b>-t</b> text</p>
<p>program NFC NDEF text.</p> <h3>YubiKey 3 and 4 only</h3>
<p><b>-m</b> mode</p>
<p>set device configuration for the YubiKey. It is parsed in the form <i>mode:cr_timeout:autoeject_timeout</i> where mode is:</p><p>0</p>
<p>OTP device only.</p>
<p>1</p>
<p>CCID device only.</p>
<p>2</p>
<p>OTP/CCID composite device.</p>
<p>3</p>
<p>U2F device only.</p>
<p>4</p>
<p>OTP/U2F composite device.</p>
<p>5</p>
<p>U2F/CCID composite device.</p>
<p>6</p>
<p>OTP/U2F/CCID composite device. Add 80 to set MODE_FLAG_EJECT, for example: 81</p><p>cr_timeout is the timeout in seconds for the YubiKey to wait on button press for challenge response (default is 15)</p>
<p>autoeject_timeout is the timeout in seconds before the card is automatically ejected in mode 81</p> <p>Removing OTP mode also disables communication between ykpersonalize and the YubiKey. Further mode changes will have to be done with ykneomgr (for CCID mode) or u2f-host (for U2F mode).</p> <h3>YubiKey 3 and above</h3>
<p><b>-S</b><i>0605...</i></p>
<p>set the scanmap to be used with the YubiKey. It must be 45 unique bytes as 90 characters. Leave argument empty to reset to the YubiKey’s default. The scanmap must be sent in the order:</p> <pre>cbdefghijklnrtuvCBDEFGHIJKLNRTUV0123456789!\t\r</pre> <p>The default scanmap in the YubiKey is:</p>
 <pre>06050708090a0b0c0d0e0f111517181986858788898a8b8c8d8e8f9195979899271e1f202122232425269e2b28</pre> <p>An example for simplified U.S. Dvorak would be:</p>
 <pre>0c110b071c180d0a0619130f120e09378c918b879c988d8a8699938f928e89b7271e1f202122232425269e2b28</pre> <p>Or for a French azerty keyboard (digits are shifted):</p>
 <pre>06050708090a0b0c0d0e0f111517181986858788898a8b8c8d8e8f9195979899a79e9fa0a1a2a3a4a5a6382b28</pre> <p>Or for a French BÉPO keyboard (French Dvorak):</p>
 <pre>0b140c0938363707130512330f0d16188b948c89b8b6b787938592b38f8d9698a79e9fa0a1a2a3a4a5a69c2b28</pre> <p>And a Turkish example (has a dotless i instead of usual i):</p>
 <pre>06050708090a0b340d0e0f111517181986858788898a8b8c8d8e8f9195979899271e1f202122232425269e2b28</pre> <p>Note that you must remove any whitespace present in these examples before using the values.</p> <h3>YubiKey 5 and above</h3>
<p><b>-D</b><i>0403...</i></p>
<p>Set the deviceinfo to use with this YubiKey.</p> <h3>YubiKey 2.3 and above</h3>
<p><b>-u</b></p>
<p>Update existing configuration, rather than overwriting. Only possible if the slot is configured as updatable.</p>
<p><b>-x</b></p>
<p>Swap configuration slot 1 and 2 inside the YubiKey. Only possible if both slots are configured as updatable.</p> <h2>TICKET FLAGS</h2>
<p><b>tab-first</b></p>
<p>Send a tab character as the first character. This is usually used to move to the next input field.</p>
<p><b>append-tab1</b></p>
<p>Send a tab character between the fixed part and the one-time password part. This is useful if you have the fixed portion equal to the user name and two input fields that you navigate between using tab.</p>
<p><b>append-tab2</b></p>
<p>Send a tab character as the last character.</p>
<p><b>append-delay1</b></p>
<p>Add a half-second delay before sending the one-time password part. This option is only valid for firmware 1.x and 2.x.</p>
<p><b>append-delay2</b></p>
<p>Add a half-second delay after sending the one-time password part. This option is only valid for firmware 1.x and 2.x.</p>
<p><b>append-cr</b></p>
<p>Add a carriage return after sending the one-time password part.</p> <h3>YubiKey 2.0 firmware and above</h3>
<p><b>protect-cfg2</b></p>
<p>When written to configuration 1, block later updates to configuration 2. When written to configuration 2, prevent configuration 1 from having the lock bit set.</p> <h3>YubiKey 2.1 firmware and above</h3>
<p><b>oath-hotp</b></p>
<p>Set OATH-HOTP mode rather than YubiKey mode. In this mode, the token functions according to the OATH-HOTP standard.</p> <h3>YubiKey 2.2 firmware and above</h3>
<p><b>chal-resp</b></p>
<p>Set challenge-response mode.</p> <h2>CONFIGURATION FLAGS</h2>
<p><b>send-ref</b></p>
<p>Send a reference string of all 16 modhex characters before the fixed part. When combined with <b>-ostrong-pw2</b> this sends a <i>!</i> before the rest of the string.</p>
<p><b>pacing-10ms</b></p>
<p>Add a 10ms delay between key presses.</p>
<p><b>pacing-20ms</b></p>
<p>Add a 20ms delay between key presses.</p>
<p><b>static-ticket</b></p>
<p>Output a fixed string rather than a one-time password. The password is still based on the AES key and should be hard to guess and impossible to remember.</p> <h3>YubiKey 1.x firmware only</h3>
<p><b>ticket-first</b></p>
<p>Send the one-time password rather than the fixed part first.</p>
<p><b>allow-hidtrig</b></p>
<p>Allow trigger through HID/keyboard by pressing caps-, num or scroll-lock twice. Not recommended for security reasons.</p> <h3>YubiKey 2.0 firmware and above</h3>
<p><b>short-ticket</b></p>
<p>Limit the length of the static string to max 16 digits. This flag only makes sense with the <b>-ostatic-ticket</b> option. When <b>-oshort-ticket</b> is used without <b>-ostatic-ticket</b> it will program the YubiKey in &quot;scan-code mode&quot;, in this mode the key sends the contents of fixed, uid and key as raw keyboard scancodes. For example, by using the fixed string <i>h:8b080f0f122c9a12150f079e</i> in this mode it will send <i>Hello World!</i> on a qwerty keyboard. This mode sends raw scan codes, so output will differ between keyboard layouts.</p>
<p><b>strong-pw1</b></p>
<p>Upper-case the two first letters of the output string. This is for compatibility with legacy systems that enforce both uppercase and lowercase characters in a password and does not add any security.</p>
<p><b>strong-pw2</b></p>
<p>Replace the first eight characters of the modhex alphabet with the numbers 0 to 7. Like <b>-ostrong-pw1</b>, this is intended to support legacy systems.</p>
<p><b>man-update</b></p>
<p>Enable user-initiated update of the static password. Only makes sense with the <b>-ostatic-ticket</b> option. This is only valid for firmware 2.x.</p> <h3>YubiKey 2.1 firmware and above</h3>
<p><b>oath-hotp8</b></p>
<p>Generate an 8-digit HOTP rather than a 6-digit one.</p>
<p><b>oath-fixed-modhex1</b></p>
<p>Send the first byte of the fixed part as modhex.</p>
<p><b>oath-fixed-modhex2</b></p>
<p>Send the first two bytes of the fixed part as modhex.</p>
<p><b>oath-fixed-modhex</b></p>
<p>Send the fixed part is as modhex.</p>
<p><b>oath-id</b>=m:OOTTUUUUUUUU</p>
<p>Configure OATH token id with a provided value. See description of this option under the 2.2 section for details, but note that a YubiKey 2.1 key can’t report its serial number and thus a token identifier value must be specified.</p> <h3>YubiKey 2.2 firmware and above</h3>
<p><b>chal-yubico</b></p>
<p>Yubico OTP challenge-response mode.</p>
<p><b>chal-hmac</b></p>
<p>Generate HMAC-SHA1 challenge responses.</p>
<p><b>hmac-lt64</b></p>
<p>Calculate HMAC on less than 64 bytes input. Whatever is in the last byte of the challenge is used as end of input marker (backtracking from end of payload).</p>
<p><b>chal-btn-trig</b></p>
<p>The YubiKey will wait for the user to press the key (within 15 seconds) before answering the challenge.</p>
<p><b>serial-btn-visible</b></p>
<p>The YubiKey will emit its serial number if the button is pressed during power-up. This option is only valid for the 2.x firmware line.</p>
<p><b>serial-usb-visible</b></p>
<p>The YubiKey will indicate its serial number in the USB iSerial field. This option is not available in the 3.0 and 3.1 firmwares.</p>
<p><b>serial-api-visible</b></p>
<p>The YubiKey will allow its serial number to be read using an API call.</p>
<p><b>oath-id</b>[=m:OOTTUUUUUUUU]</p>
<p>Configure OATH token id with a provided value, or if used without a value use the standard YubiKey token identifier.</p>
<p>The standard OATH token id for a Yubico YubiKey is (modhex) OO=ub, TT=he, (decimal) UUUUUUUU=serial number.</p>
<p>The reason for the decimal serial number is to make it easy for humans to correlate the serial number on the back of the YubiKey to an entry in a list of associated tokens for example. Other encodings can be accomplished using the appropriate oath-fixed-modhex options.</p>
<p>Note that the YubiKey must be programmed to allow reading its serial number, otherwise automatic token id creation is not possible.</p>
<p>See section &quot;5.3.4 - OATH-HOTP Token Identifier&quot; of the YubiKey manual http://yubico.com/files/YubiKey_manual-2.0.pdf for further details.</p> <h3>YubiKey 2.3 firmware and above</h3>
<p><b>use-numeric-keypad</b></p>
<p>Send scancodes for numeric keypad keypresses when sending digits - helps with some keyboard layouts. This option is only valid for the 2.x firmware line.</p>
<p><b>fast-trig</b></p>
<p>Faster triggering when only configuration 1 is available. This option is always in effect on firmware versions 3.0 and above.</p>
<p><b>allow-update</b></p>
<p>Allow updating (or swapping) of certain parameters in a configuration at a later time.</p>
<p><b>dormant</b></p>
<p>Hides/unhides a configuration stored in a YubiKey.</p> <h3>YubiKey 2.4/3.1 firmware and above</h3>
<p><b>led-inv</b></p>
<p>Inverts the behaviour of the led on the YubiKey.</p> <h3>OATH-HOTP Mode</h3>
<p>When using OATH-HOTP mode, a HMAC key of 160 bits (20 bytes, 40 chars of hex) can be supplied with <b>-a</b>.</p> <h3>Challenge-response Mode</h3>
<p>In <b>CHAL-RESP</b> mode, the token will NOT generate any keypresses when the button is pressed (although it is perfectly possible to have one slot with a keypress-generating configuration, and the other in challenge-response mode). Instead, a program capable of sending USB HID feature reports to the token must be used to send it a challenge, and read the response.</p> <h3>Modhex</h3>
<p>Modhex is a way of writing hex digits where the “digits” are chosen for being in the same place on most keyboard layouts. To convert from hex to modhex, you can use:</p>
 <pre>tr &quot;[0123456789abcdef]&quot; &quot;[cbdefghijklnrtuv]&quot;</pre> <p>To convert the other way, use:</p>
 <pre>tr &quot;[cbdefghijklnrtuv]&quot; &quot;[0123456789abcdef]&quot;</pre> <h3>EXAMPLES</h3>
<p>Programming for YubiCloud:</p>
 <pre>ouid=`dd if=/dev/urandom 2&gt;/dev/null | tr -d '[:upper:]' | tr -cd '[:xdigit:]' | fold -w12 | head -1`
ofixed=ff`dd if=/dev/urandom 2&gt;/dev/null | tr -d '[:upper:]' | tr -cd '[:xdigit:]' | fold -w10 | head -1`
ykpersonalize -1 -ouid=h:$ouid -ofixed=h:$ofixed</pre> <p>This will program a key with a random 6 byte uid and a 12 character fixed string starting with vv. This is suitable for upload to YubiCloud at https://upload.yubico.com/</p> <h3>BUGS</h3>
<p>Report ykpersonalize bugs in the issue tracker https://github.com/Yubico/yubikey-personalization/issues</p> <h3>SEE ALSO</h3>
<p>The ykpersonalize home page https://developers.yubico.com/yubikey-personalization/</p>
<p>YubiKeys can be obtained from Yubico http://www.yubico.com/</p>
