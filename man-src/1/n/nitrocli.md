---

title: "nitrocli(1)"
name: "nitrocli"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nitrocli/"
description: "nitrocli – access Nitrokey devices"
---

<p>nitrocli – access Nitrokey devices</p> <h2>SYNOPSIS</h2>
<pre><code>nitrocli [-m|--model pro|storage] [-v|--verbose] [-V|--version] command [arguments]</code></pre><h2>DESCRIPTION</h2>
<p><b>nitrocli</b> provides access to Nitrokey devices. It supports the Nitrokey Pro and the Nitrokey Storage. It can be used to access the encrypted volume, the one-time password generator, and the password safe.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--model pro</b>|<b>storage</b></dt> 
<dd>Restrict connections to the given device model. If this option is not set, nitrocli will connect to any connected Nitrokey Pro or Nitrokey Storage device.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable additional logging and control its verbosity. Logging enabled through this option will appear on the standard error stream. This option can be supplied multiple times. A single occurrence will show additional warnings. Commands sent to the device will be shown when supplied three times and full device communication is available with four occurrences. Supplying this option five times enables the highest verbosity.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the nitrocli version and exit.</dd>
</dl> <h2>COMMANDS</h2> <h3>General</h3>
<dl> 
<dt><b>nitrocli status</b></dt> 
<dd>Print the status of the connected Nitrokey device, including the stick serial number, the firmware version, and the PIN retry count.</dd> 
<dt><b>nitrocli lock</b></dt> 
<dd>Lock the Nitrokey. This command locks the password safe (see the Password safe section). On the Nitrokey Storage, it will also close any active encrypted or hidden volumes (see the Storage section).</dd> 
<dt><b>nitrocli reset</b></dt> 
<dd>Perform a factory reset on the Nitrokey. This command performs a factory reset on the OpenPGP smart card, clears the flash storage and builds a new AES key. The user PIN is reset to 123456, the admin PIN to 12345678. <p>This command requires the admin PIN. To avoid accidental calls of this command, the user has to enter the PIN even if it has been cached.</p>  </dd>
</dl> <h3>Storage</h3>
<p>The Nitrokey Storage comes with a storage area. This area is comprised of an <i>unencrypted</i> region and an <i>encrypted</i> one of fixed sizes, each made available to the user in the form of block devices. The encrypted region can optionally further be overlayed with up to four <i>hidden</i> volumes. Because of this overlay (which is required to achieve plausible deniability of the existence of hidden volumes), the burden of ensuring that data on the encrypted volume does not overlap with data on one of the hidden volumes is on the user.</p>
<dl> 
<dt><b>nitrocli storage open</b></dt> 
<dd>Open the encrypted volume on the Nitrokey Storage. The user PIN that is required to open the volume is queried using <b><a href="/docs/linux/man/1-pinentry/">pinentry</a></b>(1) and cached by <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1).</dd> 
<dt><b>nitrocli storage close</b></dt> 
<dd>Close the encrypted volume on the Nitrokey Storage.</dd> 
<dt><b>nitrocli storage status</b></dt> 
<dd>Print the status of the connected Nitrokey Storage device's storage. The printed information includes the SD card serial number, the encryption status, and the status of the volumes.</dd> 
<dt><b>nitrocli storage hidden create </b><i>slot</i> <i>start</i> <i>end</i></dt> 
<dd>Create a new hidden volume inside the encrypted volume. <i>slot</i> must indicate one of the four available slots. <i>start</i> and <i>end</i> represent, respectively, the start and end position of the hidden volume inside the encrypted volume, as a percentage of the encrypted volume's size. This command requires a password which is later used to look up the hidden volume to open. Unlike a PIN, this password is not cached by <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1).</dd> 
<dt><b>nitrocli storage hidden open</b></dt> 
<dd>Open a hidden volume. The volume to open is determined based on the password entered, which must have a minimum of six characters. Only one hidden volume can be active at any point in time and previously opened volumes will be automatically closed. Similarly, the encrypted volume will be closed if it was open.</dd> 
<dt><b>nitrocli storage hidden close</b></dt> 
<dd>Close a hidden volume.  </dd>
</dl> <h3>One-time passwords</h3>
<p>The Nitrokey Pro and the Nitrokey Storage support the generation of one-time passwords using the HOTP algorithm according to RFC 4226 or the TOTP algorithm according to RFC 6238. The required data – a name and the secret – is stored in slots. Currently, the Nitrokey devices provide three HOTP slots and 15 TOTP slots. The slots are numbered per algorithm starting at zero.</p>
<p>The TOTP algorithm is a modified version of the HOTP algorithm that also uses the current time. Therefore, the Nitrokey clock must be synchronized with the clock of the application that requests the one-time password.</p>
<dl> 
<dt><b>nitrocli otp get </b><i>slot </i>[<b>-a</b>|<b>--algorithm </b><i>algorithm</i>] <b>[-t</b>|<b>--time </b><i>time</i>]</dt> 
<dd>Generate a one-time password. <i>slot</i> is the number of the slot to generate the password from. <i>algorithm</i> is the OTP algorithm to use. Possible values are <b>hotp</b> for the HOTP algorithm according to RFC 4226 and <b>totp</b> for the TOTP algorithm according to RFC 6238 (default). Per default, this commands sets the Nitrokey's time to the system time if the TOTP algorithm is selected. If <b>--time</b> is set, it is set to <i>time</i> instead, which must be a Unix timestamp (i.e., the number of seconds since 1970-01-01 00:00:00 UTC). This command might require the user PIN (see the Configuration section).</dd> 
<dt><b>nitrocli otp set </b><i>slot name secret </i>[<b>-a</b>|<b>--algorithm </b><i>algorithm</i>] [<b>-d</b>|<b>--digits </b><i>digits</i>] [<b>-c</b>|<b>--counter </b><i>counter</i>] [<b>-t</b>|<b>--time-window </b><i>time-window</i>] [<b>-f</b>|<b>--format ascii</b>|<b>base32</b>|<b>hex</b>]</dt> 
<dd>Configure a one-time password slot. <i>slot</i> is the number of the slot to configure. <i>name</i> is the name of the slot (may not be empty). <i>secret</i> is the secret value to store in that slot. <p>The <b>--format</b> option specifies the format of the secret. If it is set to <b>ascii</b>, each character of the given secret is interpreted as the ASCII code of one byte. If it is set to <b>base32</b>, the secret is interpreted as a base32 string according to RFC 4648. If it is set to <b>hex</b>, every two characters are interpreted as the hexadecimal value of one byte. The default value is <b>hex</b>.</p> <p><i>algorithm</i> is the OTP algorithm to use. Possible values are <b>hotp</b> for the HOTP algorithm according to RFC 4226 and <b>totp</b> for the TOTP algorithm according to RFC 6238 (default). <i>digits</i> is the number of digits the one-time password should have. Allowed values are 6 and 8 (default: 6). <i>counter</i> is the initial counter if the HOTP algorithm is used (default: 0). <i>time window</i> is the time window used with TOTP in seconds (default: 30).</p> </dd> 
<dt><b>nitrocli otp clear </b><i>slot </i>[<b>-a</b>|<b>--algorithm </b><i>algorithm</i>]</dt> 
<dd>Delete the name and the secret stored in a one-time password slot. <i>slot</i> is the number of the slot to clear. <i>algorithm</i> is the OTP algorithm to use. Possible values are <b>hotp</b> for the HOTP algorithm according to RFC 4226 and <b>totp</b> for the TOTP algorithm according to RFC 6238 (default).</dd> 
<dt><b>nitrocli otp status </b>[<b>-a</b>|<b>--all</b>]</dt> 
<dd>List all OTP slots. If <b>--all</b> is not set, empty slots are ignored.  </dd>
</dl> <h3>Configuration</h3>
<p>Nitrokey devices have four configuration settings: the numlock, capslock and scrollock keys can be mapped to an HOTP slot, and OTP generation can be set to require the user PIN.</p>
<dl> 
<dt><b>nitrocli config get</b></dt> 
<dd>Print the current configuration.</dd> 
<dt><b>nitrocli config set </b>[[<b>-n</b>|<b>--numlock </b><i>slot</i>] | [<b>-N</b>|<b>--no-numlock</b>]] [[<b>-c</b>|<b>--capslock </b><i>slot</i>] | [<b>-C</b>|<b>--no-capslock</b>]] [[<b>-s</b>|<b>--scrollock </b><i>slot</i>] | [<b>-S</b>|<b>--no-scrollock</b>]] [[<b>-o</b>|<b>--otp-pin</b>] | [<b>-O</b>|<b>--no-otp-pin</b>]]</dt> 
<dd>Update the Nitrokey configuration. This command requires the admin PIN. <p>With the <b>--numlock</b>, <b>--capslock</b> and <b>--scrollock</b> options, the respective bindings can be set. <i>slot</i> is the number of the HOTP slot to bind the key to. If <b>--no-numlock</b>, <b>--no-capslock</b> or <b>--no-scrollock</b> is set, the respective binding is disabled. The two corresponding options are mutually exclusive.</p> <p>If <b>--otp-pin</b> is set, the user PIN will be required to generate one-time passwords using the <b>otp get</b> command. If <b>--no-otp-pin</b> is set, OTP generation can be performed without PIN. These two options are mutually exclusive.</p>  </dd>
</dl> <h3>Password safe</h3>
<p>The Nitrokey Pro and the Nitrokey Storage provide a password safe (PWS) with 20 slots. In each of these slots you can store a name, a login, and a password. The PWS is not encrypted, but it is protected with the user PIN by the firmware. Once the PWS is unlocked by one of the commands listed below, it can be accessed without authentication. You can use the <b>lock</b> command to lock the password safe.</p>
<dl> 
<dt><b>nitrocli pws get </b><i>slot </i>[<b>-n</b>|<b>--name</b>] [<b>-l</b>|<b>--login</b>] [<b>-p</b>|<b>--password</b>] [<b>-q</b>|<b>--quiet</b>]</dt> 
<dd>Print the content of one PWS slot. <i>slot</i> is the number of the slot. Per default, this command prints the name, the login and the password (in that order). If one or more of the options <b>--name</b>, <b>--login</b>, and <b>--password</b> are set, only the selected fields are printed. The order of the fields never changes. <p>The fields are printed together with a label. Use the <b>--quiet</b> option to suppress the labels and to only output the values stored in the PWS slot.</p> </dd> 
<dt><b>nitrocli pws set </b><i>slot name login password</i></dt> 
<dd>Set the content of a PWS slot. <i>slot</i> is the number of the slot to write. <i>name</i>, <i>login</i>, and <i>password</i> represent the data to write to the slot.</dd> 
<dt><b>nitrocli pws clear </b><i>slot</i></dt> 
<dd>Delete the data stored in a PWS slot. <i>slot</i> is the number of the slot clear.</dd> 
<dt><b>nitrocli pws status </b>[<b>-a</b>|<b>--all</b>]</dt> 
<dd>List all PWS slots. If <b>--all</b> is not set, empty slots are ignored.  </dd>
</dl> <h3>PINs</h3>
<p>Nitrokey devices have two PINs: the user PIN and the admin PIN. The user PIN must have at least six, the admin PIN at least eight characters. The user PIN is required for commands such as <b>otp get</b> (depending on the configuration) and for all <b>pws</b> commands. The admin PIN is usually required to change the device configuration.</p>
<p>Each PIN has a retry counter that is decreased with every wrong PIN entry and reset if the PIN was entered correctly. The initial retry counter is three. If the retry counter for the user PIN is zero, you can use the <b>pin unblock</b> command to unblock and reset the user PIN. If the retry counter for the admin PIN is zero, you have to perform a factory reset using the <b>reset</b> command or <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1). Use the <b>status</b> command to check the retry counters.</p>
<dl> 
<dt><b>nitrocli pin clear</b></dt> 
<dd>Clear the PINs cached by the other commands. Note that cached PINs are associated with the device they belong to and the <b>clear</b> command will only clear the PIN for the currently used device, not all others.</dd> 
<dt><b>nitrocli pin set </b><i>type</i></dt> 
<dd>Change a PIN. <i>type</i> is the type of the PIN that will be changed: <b>admin</b> to change the admin PIN or <b>user</b> to change the user PIN. This command only works if the retry counter for the PIN type is at least one. (Use the <b>status</b> command to check the retry counters.)</dd> 
<dt><b>nitrocli pin unblock</b></dt> 
<dd>Unblock and reset the user PIN. This command requires the admin PIN. The admin PIN cannot be unblocked. This operation is equivalent to the unblock PIN option provided by <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1) (using the <b>--change-pin</b> option).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The program honors a set of environment variables that can be used to suppress interactive PIN entry through <b><a href="/docs/linux/man/1-pinentry/">pinentry</a></b>(1). The following variables are recognized:</p>
<dl> 
<dt><b>NITROCLI_ADMIN_PIN</b></dt> 
<dd>The admin PIN to use.</dd> 
<dt><b>NITROCLI_USER_PIN</b></dt> 
<dd>The user PIN to use.</dd> 
<dt><b>NITROCLI_NEW_ADMIN_PIN</b></dt> 
<dd>The new admin PIN to set. This variable is only used by the <b>pin set</b> command for the <b>admin</b> type.</dd> 
<dt><b>NITROCLI_NEW_USER_PIN</b></dt> 
<dd>The new user PIN to set. This variable is only used by the <b>pin set</b> command for the <b>user</b> type.</dd> 
<dt><b>NITROCLI_PASSWORD</b></dt> 
<dd>A password used by commands that require one (e.g., <b>storage hidden open</b>).</dd> 
<dt><b>NITROCLI_NO_CACHE</b></dt> 
<dd>If this variable is present in the environment, do not cache any inquired secrets using <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1) but ask for them each time they are needed. Note that this variable does not cause any cached secrets to be cleared. If a secret is already in the cache it will be ignored, but left otherwise untouched. Use the <b>pin clear</b> command to clear secrets from the cache.  </dd>
</dl> <h2>EXAMPLES</h2> <h3>Storage</h3>
<p>Create a hidden volume in the first available slot, starting at half the size of the encrypted volume (i.e., 50%) and stretching all the way to its end (100%): <br/> $ <b>nitrocli storage hidden create 0 50 100</b></p>
 <h3>One-time passwords</h3>
<p>Configure a one-time password slot with a hexadecimal secret representation: <br/> $ <b>nitrocli otp set 0 test-rfc4226 3132333435363738393031323334353637383930 --algorithm hotp</b> <br/> $ <b>nitrocli otp set 1 test-foobar 666F6F626172 --algorithm hotp</b> <br/> $ <b>nitrocli otp set 0 test-rfc6238 3132333435363738393031323334353637383930 --algorithm totp --digits 8</b></p>
<p>Configure a one-time password slot with an ASCII secret representation: <br/> $ <b>nitrocli otp set 0 test-rfc4226 12345678901234567890 --format ascii --algorithm hotp</b> <br/> $ <b>nitrocli otp set 1 test-foobar foobar --format ascii --algorithm hotp</b> <br/> $ <b>nitrocli otp set 0 test-rfc6238 12345678901234567890 --format ascii --algorithm totp --digits 8</b></p>
<p>Configure a one-time password slot with a base32 secret representation: <br/> $ <b>nitrocli otp set 0 test-rfc4226 gezdgnbvgy3tqojqgezdgnbvgy3tqojq --format base32 --algorithm hotp</b> <br/> $ <b>nitrocli otp set 1 test-foobar mzxw6ytboi====== --format base32 --algorithm hotp</b> <br/> $ <b>nitrocli otp set 0 test-rfc6238 gezdgnbvgy3tqojqgezdgnbvgy3tqojq --format base32 --algorithm totp --digits 8</b></p>
<p>Generate a one-time password: <br/> $ <b>nitrocli otp get 0 --algorithm hotp</b> <br/> 755224 <br/> $ <b>nitrocli otp get 0 --algorithm totp --time 1234567890</b> <br/> 89005924</p>
<p>Clear a one-time password slot: <br/> $ <b>nitrocli otp clear 0 --algorithm hotp</b></p>
 <h3>Configuration</h3>
<p>Query the configuration: <br/> $ <b>nitrocli config get</b> <br/> Config: <br/> numlock binding: not set <br/> capslock binding: not set <br/> scrollock binding: not set <br/> require user PIN for OTP: true</p>
<p>Change the configuration: <br/> $ <b>nitrocli config set --otp-pin</b></p>
 <h3>Password safe</h3>
<p>Configure a PWS slot: <br/> $ <b>nitrocli pws set 0 example.org john.doe passw0rd</b></p>
<p>Get the data from a slot: <br/> $ <b>nitrocli pws get 0</b> <br/> name: example.org <br/> login: john.doe <br/> password: passw0rd</p>
<p>Copy the password to the clipboard (requires <b><a href="/docs/linux/man/1-xclip/">xclip</a></b>(1)). <br/> $ <b>nitrocli pws get 0 --password --quiet | xclip -in</b></p>
<p>Query the PWS slots: <br/> $ <b> nitrocli pws status</b> <br/> slot	name <br/> 0	example.org</p>
