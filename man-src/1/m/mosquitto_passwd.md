---

title: "mosquitto_passwd(1)"
name: "mosquitto_passwd"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mosquitto_passwd/"
description: "mosquitto_passwd – manage password files for mosquitto"
---

<p>mosquitto_passwd – manage password files for mosquitto</p> <h2>SYNOPSIS</h2>
<p>mosquitto_passwd [-H hash] [-c | -D] passwordfile username</p><p>mosquitto_passwd [-H hash] -b passwordfile username password</p><p>mosquitto_passwd -U passwordfile</p><h2>DESCRIPTION</h2>
<p><b>mosquitto_passwd</b> is a tool for managing password files for the mosquitto MQTT broker.</p>
<p>Usernames must not contain &quot;:&quot;. Passwords are stored in a similar format to <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3).</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Run in batch mode. This allows the password to be provided at the command line which can be convenient but should be used with care because the password will be visible on the command line and in command history.</p>
<p><b>-c</b></p>
<p>Create a new password file. If the file already exists, it will be overwritten. If the filename is specified as a dash <b>-</b> then the output will be to stdout. This only really makes sense with <b>-b</b>.</p>
<p><b>-D</b></p>
<p>Delete the specified user from the password file.</p>
<p><b>-H</b></p>
<p>Choose the hash to use. Can be one of <i>argon2id</i>, <i>sha512-pbkdf2</i>, or <i>sha512</i>. Defaults to <i>argon2id</i>. The <i>sha512</i> option is provided for creating password files for use with Mosquitto 1.6 and earlier.</p>
<p><b>-U</b></p>
<p>This option can be used to upgrade/convert a password file with plain text passwords into one using hashed passwords. It will modify the specified file. It does not detect whether passwords are already hashed, so using it on a password file that already contains hashed passwords will generate new hashes based on the old hashes and render the password file unusable.</p>
<p><b>passwordfile</b></p>
<p>The password file to modify.</p>
<p><b>username</b></p>
<p>The username to add/update/delete.</p>
<p><b>password</b></p>
<p>The password to use when in batch mode.</p> <h2>EXIT STATUS</h2>
<p>mosquitto_passwd returns zero on success or non-zero on error.</p> <h2>EXAMPLES</h2>
<p>Add a user to a new password file:</p>

<p>•mosquitto_passwd -c /etc/mosquitto/passwd ral</p>
<p>Add a user to an existing password file:</p>

<p>•mosquitto_passwd /etc/mosquitto/passwd ral</p>
<p>Add a user to an existing password file, passing the password on the command line:</p>

<p>•mosquitto_passwd -b /etc/mosquitto/passwd ral z2Dr0BsvtZ</p>
<p>Update the password for a user in an existing password file:</p>

<p>•mosquitto_passwd /etc/mosquitto/passwd ral</p>
<p>Add a user to an existing password file using the sha512 hash for Mosquitto 1.6 compatibility:</p>

<p>•mosquitto_passwd -H sha512 /etc/mosquitto/passwd ral</p>
<p>Delete a user from a password file</p>

<p>•mosquitto_passwd -D /etc/mosquitto/passwd ral</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>MOSQUITTO_UNSAFE_ALLOW_SYMLINKS</b></p>
<p>By default, sensitive file with a path including a symbolic link will be refused to be loaded. Set this environment variable to any value to allow load files through symbolic links. Note that making use of this variable could expose you to symlink attacks and so it should only be used in cases where you are absolutely sure this is not a risk.</p> <h2>BUGS</h2>
<p><b>mosquitto</b> bug information can be found at <b>https://github.com/eclipse-mosquitto/mosquitto/issues</b></p> <h2>SEE ALSO</h2>
<p><b>mosquitto</b>(7), <b><a href="/docs/linux/man/8-mosquitto/">mosquitto</a></b>(8), <b><a href="/docs/linux/man/5-mosquitto-conf/">mosquitto.conf</a></b>(5), <b><a href="/docs/linux/man/7-mqtt/">mqtt</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Roger Light &lt;roger@atchoo.org&gt;</p>
