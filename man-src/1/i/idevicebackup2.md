---

title: "idevicebackup2(1)"
name: "idevicebackup2"
section: "1"
letter: "i"
url: "/docs/linux/man/1-idevicebackup2/"
description: "idevicebackup2 – Create or restore backups for devices running iOS 4 or later."
---

<p>idevicebackup2 – Create or restore backups for devices running iOS 4 or later.</p> <h2>SYNOPSIS</h2>
<pre><code>idevicebackup2 [OPTIONS] CMD [CMDOPTIONS] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>Create or restore backup in/from the specified directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-u, --udid UDID</b></dt> 
<dd>target specific device by UDID.</dd> 
<dt><b>-s, --source UDID</b></dt> 
<dd>use backup data from device specified by UDID.</dd> 
<dt><b>-i, --interactive</b></dt> 
<dd>request passwords interactively on the command line.</dd> 
<dt><b>-n, --network</b></dt> 
<dd>connect to network device.</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>enable communication debugging.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>prints usage information.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>prints version information.  </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>backup</b></dt> 
<dd>create backup for the device.</dd> 
<dt><b>	--full</b></dt> 
<dd>force full backup from device.</dd> 
<dt><b>restore</b></dt> 
<dd>restore last backup to the device.</dd> 
<dt><b>	--system</b></dt> 
<dd>restore system files, too.</dd> 
<dt><b>	--no-reboot</b></dt> 
<dd>do NO reboot the system when done.</dd> 
<dt><b>	--copy</b></dt> 
<dd>create a copy of backup folder before restoring.</dd> 
<dt><b>	--settings</b></dt> 
<dd>restore device settings from the backup.</dd> 
<dt><b>	--remove</b></dt> 
<dd>remove items which are not being restored.</dd> 
<dt><b>	--skip-apps</b></dt> 
<dd>do not trigger re-installation of apps after restore.</dd> 
<dt><b>	--password PWD</b></dt> 
<dd>supply the password for the encrypted source backup. If omitted, the password will be requested in interactive mode (<b>-i</b>), or it can be passed using the environment variable <b>BACKUP_PASSWORD</b>.</dd> 
<dt><b>info</b></dt> 
<dd>show details about last completed backup of device.</dd> 
<dt><b>list</b></dt> 
<dd>list files of last completed backup in CSV format.</dd> 
<dt><b>unback</b></dt> 
<dd>unpack a completed backup in DIRECTORY/_unback_/</dd> 
<dt><b>encryption on|off [PWD]</b></dt> 
<dd>enable or disable backup encryption. The password will be requested in interactive mode (<b>-i</b>) if omitted, or it can be passed using the environment variable <b>BACKUP_PASSWORD</b>.</dd> 
<dt><b>changepw [OLD NEW]</b></dt> 
<dd>change backup password on target device. The passwords will be requested in interactive mode (<b>-i</b>) if omitted, or they can be passed using the environment variables <b>BACKUP_PASSWORD</b> (old password) and <b>BACKUP_PASSWORD_NEW</b> (new password) respectively.</dd> 
<dt><b>cloud on|off</b></dt> 
<dd>enable or disable cloud use (requires iCloud account).</dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2>
<p>Passing passwords on the command line is not advised, since it might reveal the backup password to other users via process list or command line history. Use interactive mode (<b>-i</b>) or pass them via environment variable(s) as mentioned in the description of the respective commands above.</p> <h2>AUTHORS</h2>
<p>Martin Szulecki</p>
<p>Nikias Bassen</p>
 <h2>ON THE WEB</h2>
<p>https://libimobiledevice.org</p>
<p>https://github.com/libimobiledevice/libimobiledevice</p>
