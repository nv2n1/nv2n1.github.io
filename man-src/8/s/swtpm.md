---
title: "swtpm(8)"
name: "swtpm"
section: "8"
letter: "s"
url: "/docs/linux/man/8-swtpm/"
description: "swtpm – TPM Emulator for TPM 1.2 and 2.0"
---

<p>swtpm – TPM Emulator for TPM 1.2 and 2.0</p> <h2>SYNOPSIS</h2>
<p>swtpm socket [OPTIONS]</p><p>swtpm chardev [OPTIONS]</p><p>swtpm cuse [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>swtpm</b> implements a TPM software emulator built on libtpms. It provides access to TPM functionality over a TCP/IP socket interface or it can listen for commands on a character device, or create a CUSE (character device in userspace) interface for receiving of TPM commands.</p>
<p>Unless corresponding command line parameters are used, the <b>swtpm</b> socket version requires that the environment variable <i>TPM_PORT</i> be set to the TCP/IP port the process is supposed to listen on for TPM request messages.</p>
<p>Similarly, the environment variable <i>TPM_PATH</i> can be set and contain the name of a directory where the TPM can store its persistent state into.</p>
<p>The <b>swtpm</b> process can be gracefully terminated by sending a <i>SIGTERM</i> signal to it.</p>
<p>The <b>swtpm</b> cuse version requires root rights to start the TPM.</p> <h2>Options for socket interface</h2>
<p>The following options are supported if the <i>socket</i> interface is chosen:</p>
<dl> 
<dt><b>-p|--port &lt;port</b>&gt;</dt> 
<dd>Use the given port rather than using the environment variable TPM_PORT.</dd> 
<dt><b>-t|--terminate</b></dt> 
<dd>Terminate the TPM after the client has closed the data channel connection (TCP only).</dd> 
<dt><b>--server [type=tcp][,port=&lt;port&gt;[,bindaddr=&lt;address&gt; [,ifname=&lt;ifname&gt;]]][,fd=&lt;fd&gt;][,disconnect]</b></dt> 
<dd>Expect TCP connections on the given port; if a port is not provided a file descriptor must be passed with the fd parameter and the commands are read from this file descriptor then. If a port is provided the <i>bind address</i> on which to listen for TCP connections can be provided as well; the default bind address is 127.0.0.1. If a link local IPv6 address is provided, the name of the interface to bind to must be provided with <i>ifname</i>. <p>This parameter enables a persistent connection by default unless the disconnect option is given. This parameter should be used rather than the -p and --fd options.</p> </dd> 
<dt><b>--server type=unixio[,path=&lt;path&gt;][,fd=&lt;fd&gt;] [,mode=&lt;0...&gt;][,uid=&lt;uid&gt;][,gid=&lt;gid&gt;]</b></dt> 
<dd>Expect UnixIO connections on the given path. If no path is provided, a file descriptor must be passed instead. The mode parameter allows a user to set the file mode bits of the UnixIO path. The mode bits value must be given as an octal number starting with a '0'. The default value is 0770. uid and gid set the ownership of the UnixIO socket's path. This operation requires root privileges.</dd>
</dl> <h2>Options for character device interface</h2>
<p>The following options are supported if the <i>chardev</i> interface is chosen:</p>
<dl> 
<dt><b>-c|--chardev &lt;device path</b>&gt;</dt> 
<dd>Use the given device to listen for TPM commands and send response on.</dd> 
<dt><b>--vtpm-proxy</b></dt> 
<dd>Create a Linux vTPM proxy device instance and read TPM commands from its backend device.</dd>
</dl> <h2>Options for the CUSE interface</h2>
<p>The following options are supported if the <i>cuse</i> interface is chosen:</p>
<dl> 
<dt><b>-n|--name &lt;NAME</b>&gt;</dt> 
<dd>The TPM will use a device with the given name. A device with the given name will be created in /dev. This is a mandatory option.</dd> 
<dt><b>-M|--maj &lt;MAJOR</b>&gt;</dt> 
<dd>Create the device with the given major number.</dd> 
<dt><b>-m|--min &lt;MINOR</b>&gt;</dt> 
<dd>Create the device with the given minor number.</dd>
</dl> <h2>Options for socket and character device interfaces:</h2>
<p>The following options are supported by the socket and character device interfaces:</p>
<dl> 
<dt><b>-f|--fd &lt;fd</b>&gt;</dt> 
<dd>Use the given socket file descriptor or character device file descriptor for receiving TPM commands and sending responses. For the socket interface, this option automatically assumes -t.</dd> 
<dt><b>-d|--daemon</b></dt> 
<dd>Daemonize the process.</dd> 
<dt><b>--ctrl type=[unixio|tcp][,path=&lt;path&gt;] [,port=&lt;port&gt;[,bindaddr=&lt;address&gt;[,ifname=&lt;ifname&gt;]]] [,fd=&lt;filedescriptor&gt;|clientfd=&lt;filedescriptor&gt;] [,mode=&lt;0...&gt;][,uid=&lt;uid&gt;][,gid=&lt;gid&gt;][,terminate] </b></dt> 
<dd>This option adds a control channel to the TPM. The control channel can either use a UnixIO socket with a given <i>path</i> or <i>filedescriptor</i> or it can use a TCP socket on the given <i>port</i> or <i>filedescriptor</i>. If a port is provided the <i>bind address</i> on which to listen for TCP connections can be provided as well; the default bind address is 127.0.0.1. If a link local IPv6 address is provided, the name of the interface to bind to must be provided with <i>ifname</i>. <p>The <i>mode</i> parameter allows a user to set the file mode bits of the UnixIO path. The mode bits value must be given as an octal number starting with a '0'. The default value is 0770. <i>uid</i> and <i>gid</i> set the ownership of the UnixIO socket's path. This operation requires root privileges.</p> <p>The <i>terminate</i> parameter enables the automatic termination of swtpm when the control channel connection has been lost. This is useful in scenarios where the control channel connection is held permanently, such as by QEMU, and swtpm should terminate upon abnormal termination of the client that could not send a CMD_SHUTDOWN via the control channel anymore.</p> <p>The control channel enables out-of-band control of the TPM, such as resetting the TPM.</p> </dd>
</dl> <h2>Options for all interfaces</h2>
<p>The following options are support by all interfaces:</p>
<dl> 
<dt><b>--tpmstate dir=&lt;dir&gt;|backend-uri=&lt;uri&gt;[,mode=&lt;0...&gt;][,lock]</b></dt> 
<dd>Use the given path rather than using the environment variable TPM_PATH. <p>If <i>dir</i> is specified, the TPM state files will be written to the <i>dir</i> with the given file <i>mode</i> bits. This value must be given as an octal number starting with a '0'. The default value is 0640.</p> <p>If <i>backend-uri</i> is specified, the TPM state data will be stored to the URI. Currently <i>backend-uri=dir://&lt;path_to_dir</i>&gt; and <i>backend-uri=file://&lt;path_to_dir</i>&gt; are available. For 'dir://', the URI should specify the path to the directory where files are stored. If <i>path_to_dir</i> starts with a '/' then the path is interpreted as an absolute path, otherwise it is a path relative to the current directory. For 'file://', the URI should specify a single file or block device where TPM state will be stored. A blockdevice must exist already and be big enough to store all state. (since v0.7)</p> <p>If <i>lock</i> is specified then the TPM storage backend will lock the TPM state file to avoid concurrent access to it by another swtpm instance. The default value, if this option parameter is missing, depends on the storage backend. For the directory-backend the default is that locking is always enabled, and therefore this option parameter does not need to be given. For the file backend it is required since the default is that locking is not automatically enabled. To avoid locking, <i>lock=false</i> can be used.</p> </dd> 
<dt><b>--tpm2</b></dt> 
<dd>Choose TPM 2 functionality; by default a TPM 1.2 is chosen.</dd> 
<dt><b>--log [fd=&lt;fd&gt;|file=&lt;path&gt;][,level=&lt;n&gt;] [,prefix=&lt;prefix&gt;][,truncate]</b></dt> 
<dd>Enable logging to a file given its file descriptor or its path. Use '-' for path to suppress the logging. <p>The level parameter allows a user to choose the level of logging. Starting at log level 5, libtpms debug logging is activated.</p> <p>All logged lines will be prefixed with prefix. By default no prefix is prepended.</p> <p>If <i>truncate</i> is passed, the log file will be truncated.</p> </dd> 
<dt><b>--locality reject-locality-4[,allow-set-locality]</b></dt> 
<dd>The <i>reject-locality-4</i> parameter will cause TPM error messages to be returned for requests to set the TPM into locality 4. <p>The <i>allow-set-locality</i> parameter allows the swtpm to receive TPM/TPM2_SetLocality commands. This is parameter is useful if the Linux VTPM proxy driver access is enabled by file descriptor passing. This option is implied by the <i>--vtpm-proxy</i> option and therefore need not be explicitly set if this option is passed. In all other cases care should be taken as to who can send the TPM/TPM2_SetLocality command.</p> </dd> 
<dt><b>--key file=&lt;keyfile&gt;|fd=&lt;fd&gt; [,format=&lt;hex|binary&gt;][,mode=aes-cbc|aes-256-cbc], [remove[=true|false]]</b></dt> 
<dd>Enable encryption of the state files of the TPM. The keyfile must contain an AES key of supported size; 128 bit (16 bytes) and 256 bit (32 bytes) keys are supported. <p>The key may be in binary format, in which case the file size must be 16 or 32 bytes. If the key is in hex format (default), the key may consist of 32 or 64 hex digits starting with an optional '0x'.</p> <p>The <i>mode</i> parameter indicates which block chaining mode is to be used. Currently aes-cbc (aes-128-cbc) and aes-256-cbc are supported. The encrypted data is integrity protected using encrypt-then-mac.</p> <p>The <i>remove</i> parameter will attempt to remove the given keyfile once the key has been read.</p> </dd> 
<dt><b>--key pwdfile=&lt;passphrase file&gt;|pwdfd=&lt;fd&gt; [,mode=aes-cbc|aes-256-cbc][remove[=true|false]][,kdf=sha512|pbkdf2]</b></dt> 
<dd>This variant of the key parameter allows a user to provide a passphrase in a file. The file is read and a key is derived from it using either a SHA512 hash or PBKDF2. By default PBKDF2 is used.</dd> 
<dt><b>--migration-key file=&lt;keyfile&gt;|fd=&lt;fd&gt; [,format=&lt;hex|binary&gt;][,mode=aes-cbc|aes-256-cbc] [,remove[=true|false]]</b></dt> 
<dd>The availability of a migration key ensures that the state of the TPM will not be revealed in unencrypted form when the TPM state blobs are retrieved through the ioctl interface. The migration key is not used for encrypting TPM state written to files, this is what the <i>--key</i> parameter is used for. <p>The migration key and the key used for encrypting the TPM state files may be the same.</p> <p>While the key for the TPM state files needs to stay with those files it encrypts, the migration key needs to stay with the TPM state blobs. If for example the state of the TPM is migrated between hosts in a data center, then the TPM migration key must be available at all the destinations, so in effect it may have to be a key shared across all machines in the datacenter. In contrast to that, the key used for encrypting the TPM state <b>files</b> can be different for each TPM and need only be available on the host where the TPM state resides.</p> <p>The migration key enables the encryption of the TPM state blobs. The keyfile must contain an AES key of supported size; 128 bit (16 bytes) and 256 bit (32 bytes) keys are supported.</p> <p>The key may be in binary format, in which case the file size must be 16 or 32 bytes. If the key is in hex format (default), the key may consist of 32 or 64 hex digits starting with an optional '0x'.</p> <p>The <i>mode</i> parameter indicates which block chaining mode is to be used. Currently aes-cbc (aes-128-cbc) and aes-256-cbc are supported. The encrypted data is integrity protected using encrypt-then-mac.</p> <p>The <i>remove</i> parameter will attempt to remove the given keyfile once the key has been read.</p> </dd> 
<dt><b>--migration-key pwdfile=&lt;passphrase file&gt;|pwdfd=&lt;fd&gt; [,mode=aes-cbc|aes-256-cbc][,remove[=true|false]][,pdf=sha512|pbkdf2]</b></dt> 
<dd>This variant of the key parameter allows a user to provide a passphrase in a file. The file is read and a key is derived from it using either a SHA512 hash or PBKDF2. By default PBKDF2 is used.</dd> 
<dt><b>--pid file=&lt;pidfile&gt;|fd=&lt;filedescriptor&gt;</b></dt> 
<dd>This options allows a user to set the name of file where the process ID (pid) of the TPM will be written into. It is also possible to pass a file descriptor to a file that has been opened for writing.</dd> 
<dt><b>-r|--runas &lt;owner&gt;</b></dt> 
<dd>Switch to the given user. This option can only be used when swtpm is started as root.</dd> 
<dt><b>-R|--chroot &lt;path&lt;gt</b>&gt;</dt> 
<dd>Chroot to the given directory at startup. This option can only be used when swtpm is started as root.</dd> 
<dt><b>--seccomp action=none|log|kill</b> (since v0.2)</dt> 
<dd>This option allows a user to select the action to take by the seccomp profile when a syscall is executed that is not allowed. The default is <i>kill</i>. To disable the seccomp profile, choose <i>none</i>. The <i>log</i> action logs offending syscalls. The <i>log</i> action is only available if libseccomp supports logging. <p>This option is only available on Linux and only if swtpm was compiled with libseccomp support.</p> </dd> 
<dt><b>--flags [not-need-init][,startup-clear|startup-state|startup-deactivated|startup-none][,disable-auto-shutdown]</b></dt> 
<dd>The <i>not-need-init</i> flag enables the TPM to accept TPM commands right after start without requiring an INIT to be sent to it through the command channel (see the '-i' option of swtpm_ioctl). <p>The <i>startup</i> options cause a TPM_Startup or TPM2_Startup command to automatically be sent. The <i>startup-deactivated</i> option is only valid for a TPM 1.2. These options imply <i>not-need-init</i>, except for the <i>startup-none</i> option, which results in no command being sent.</p> <p>If <i>--vtpm-proxy</i> is used, <i>startup-clear</i> is automatically chosen but this can be changed with this option.</p> <p>The <i>disable-auto-shutdown</i> flag prevents swtpm from automatically sending a <b>TPM2_Shutdown()</b> before the reset of a TPM 2 or before the swtpm process is terminated. When this flag is not provide swtpm will send this command to avoid increasing the dictionary attack (DA) lockout counter and ultimately a DA lockout by the TPM 2 due to omission of sending a required <b>TPM2_Shutdown()</b> before TPM 2 reset or swtpm process termination.</p> </dd> 
<dt><b>--print-capabilities</b> (since v0.2)</dt> 
<dd>Print capabilities that were added to swtpm after version 0.1. The output may contain the following:  <pre>    {
      &quot;type&quot;: &quot;swtpm&quot;,
      &quot;features&quot;: [
        &quot;tpm-1.2&quot;,
        &quot;tpm-2.0&quot;,
        &quot;tpm-send-command-header&quot;,
        &quot;flags-opt-startup&quot;,
        &quot;flags-opt-disable-auto-shutdown&quot;,
        &quot;cmdarg-seccomp&quot;,
        &quot;cmdarg-key-fd&quot;,
        &quot;cmdarg-pwd-fd&quot;,
        &quot;cmdarg-print-states&quot;,
        &quot;cmdarg-chroot&quot;,
        &quot;cmdarg-migration&quot;,
        &quot;nvram-backend-dir&quot;,
        &quot;nvram-backend-file&quot;,
        &quot;rsa-keysize-1024&quot;,
        &quot;rsa-keysize-2048&quot;,
        &quot;rsa-keysize-3072&quot;,
        &quot;cmdarg-profile&quot;,
        &quot;cmdarg-print-profiles&quot;,
        &quot;profile-opt-remove-disabled&quot;,
        &quot;cmdarg-print-info&quot;,
        &quot;tpmstate-opt-lock&quot;
      ],
      &quot;version&quot;: &quot;0.7.0&quot;
    }
    </pre> <p>The version field is available since v0.7.</p> <p>The meaning of the feature verbs is as follows:</p> </dd>
</dl> <dl> 
<dt><b>tpm-1.2</b> (since v0.7)</dt> 
<dd>TPM 1.2 emulation is supported (libtpms is compiled with 1.2 support).</dd> 
<dt><b>tpm-2.0</b> (since v0.7)</dt> 
<dd>TPM 2 emulation is supported (libtpms is compiled with 2.0 support). <p>(the <i>--tpm2</i> option is supported)</p> </dd> 
<dt><b>cmdarg-seccomp</b> (since v0.2)</dt> 
<dd>The <i>--seccomp</i> option is supported.</dd> 
<dt><b>cmdarg-key-fd</b> (since v0.2)</dt> 
<dd>The <i>--key</i> option supports the <i>fd=</i> parameter.</dd> 
<dt><b>cmdarg-pwd-fd</b> (since v0.2)</dt> 
<dd>The <i>--key</i> option supports the <i>pwdfd=</i> parameter.</dd> 
<dt><b>cmdarg-print-states</b> (since v0.7)</dt> 
<dd>The <i>--print-states</i> option is supported.</dd> 
<dt><b>cmdarg-chroot</b> (since v0.8)</dt> 
<dd>The <i>--chroot</i> option is supported.</dd> 
<dt><b>cmdarg-migration</b> (since v0.8)</dt> 
<dd>The <i>--migration</i> option is supported.</dd> 
<dt><b>nvram-backend-dir</b> (since v0.7)</dt> 
<dd>The <i>--tpmstate</i> option supports the <i>backend-uri=dir://...</i> parameter.</dd> 
<dt><b>nvram-backend-file</b> (since v0.7)</dt> 
<dd>The <i>--tpmstate</i> option supports the <i>backend-uri=file://...</i> parameter.</dd> 
<dt><b>tpm-send-command-header</b> (since v0.2)</dt> 
<dd>The TPM 2 commands may be prefixed by a header that carries a 4-byte command, 1 byte for locality, and 4-byte TPM 2 command length indicator. The TPM 2 will respond by prepending a 4-byte response indicator and a 4-byte trailer. All data is sent in big endian format.</dd> 
<dt><b>flags-opt-startup</b> (since v0.3)</dt> 
<dd>The <i>--flags</i> option supports the <i>startup-...</i> options.</dd> 
<dt><b>flags-opt-disable-auto-shutdown</b> (since v0.8)</dt> 
<dd>The <i>--flags</i> option supports the <i>disable-auto-shutdown</i> flag.</dd> 
<dt><b>rsa-keysize-2048</b> (since v0.4)</dt> 
<dd>The TPM 2 supports the shown RSA key sizes. If none of the rsa-keysize verbs is shown then only RSA 2048 bit keys are supported.</dd> 
<dt><b>cmdarg-profile</b> (since v0.10)</dt> 
<dd>The option <i>--profile</i> is supported to set a profile for a TPM 2 with either one of the option parameters <i>name=</i>, <i>profile=</i>, <i>fd=</i>, or <i>file=</i>.</dd> 
<dt><b>cmdarg-print-profiles</b> (since v0.10)</dt> 
<dd>The option <i>--print-profiles</i> is supported.</dd> 
<dt><b>profile-opt-remove-disabled</b> (since v0.10)</dt> 
<dd>The <i>--profile</i> option supports the <i>remove-disabled</i> option parameter.</dd> 
<dt><b>cmdard-print-info</b> (since v0.10)</dt> 
<dd>The option <i>--print-info</i> is supported.</dd> 
<dt><b>tpmstate-opt-lock</b> (since v0.10)</dt> 
<dd>The option parameter <i>lock</i> for the <i>--tpmstate</i> option is supported.</dd>
</dl> 
<dl> 
<dt><b>--print-states</b> (since v0.7)</dt> 
<dd>This option allows to print out the TPM 1.2 or TPM 2 state blobs that are currently stored in a storage backend. This option requires that the storage backend be specified using the <i>--tpmstate</i> option and if TPM 2 state blobs are supposed to be shown, the <i>--tpm2</i> option must be passed. <p>The following shows the JSON output of this option. It indicates that the 'permall' and 'volatile' states are available.</p>  <pre>    {
      &quot;type&quot;: &quot;swtpm&quot;,
      &quot;states&quot;: [
        {
          &quot;name&quot;: &quot;permall&quot;,
          &quot;size&quot;: 6013
        }, {
          &quot;name&quot;: &quot;volatile&quot;,
          &quot;size&quot;: 1087
        }
      ]
    }
    </pre> </dd> 
<dt><b>--migration [incoming][,release-lock-outgoing]</b></dt> 
<dd>This option allows to control the locking of the NVRAM storage for the purpose of supporting migration between hosts that have shared storage setup for the swtpm's state directory and if locking is supported by the storage backend. The directory storage backend for example supports locking and therefore requires usage of this option in case of shared storage. When providing the <i>incoming</i> option parameter swtpm defers the locking of the NVRAM until the state blobs are received or until the first TPM command is processed if no state blobs were received. The <i>release-lock-outgoing</i> option parameter causes swtpm to release any NVRAM lock once the TPM's 'savestate' blob is received from swtpm. To avoid releasing the lock too early the 'permanent' and 'volatile' state blobs must be received before the 'savestate' blob.</dd> 
<dt><b>--profile name=&lt;profile-name&gt;|profile=&lt;json-profile&gt;|file=&lt;filename&gt;|fd=&lt;fd&gt;[,remove-disabled=check|fips-host]</b> (since v0.10)</dt> 
<dd>This option allows to set a profile for a TPM 2. A built-in profile can be selected by its name using the option parameter <i>name=</i>. With the <i>profile=</i> option parameter a JSON-formatted profile can be passed directly. With the <i>file=</i> option parameter a JSON-formatted profile will be read from a file. The <i>fd=</i> option parameter allows to read it from a file descriptor. <p>Profiles must reference the name of a built-in profile. Note that only the 'custom' profile, or profiles whose name starts with 'custom:', may be modified and provide a list of algorithms, commands, or attributes that control which crypto algorithms a TPM 2 enables. If either one of these lists is not given then the corresponding list from the built-in 'custom' profile is used.</p> <p>The following command line option selects the 'custom' profile under the new name 'custom:test' with the 'fips-host' attribute set:</p> </dd>
</dl> 
<pre>  [...] --profile '{&quot;Name&quot;:&quot;custom:test&quot;, &quot;Attributes&quot;:&quot;fips-host&quot;}'
</pre> <p>The profile can only be set the very first time that a TPM 2 instance is started and for as long as no state file exists. The profile cannot be changed anymore afterwards and, if passed again using this option, an error will occur.</p>
<p>The <i>remove-disabled</i> option parameter tells swtpm to remove those algorithms from the profile that are disabled when FIPS is enabled on a host (<i>fips-host</i> parameter; reference is RHEL 9.4+ FIPS mode) and OpenSSL's access to crypto algorithms is restricted. The <i>check</i> parameter can be used to check that an algorithm is in fact disabled before removing it. This option is only supported if the <i>custom</i> profile is chosen. In this case it will (currently) do the following:</p>
<ul> <li>remove camellia, tdes, and rsaes (RSA encryption with PKCS#1 v1.5 padding)</li> <li>disable signature support (RSA and EC) over SHA1</li> <li>disable unpadded RSA encryption</li> <li>set the minimum size for RSA keys to 2048 bits</li> <li>set the minimum size for EC keys to 224 bits</li>
</ul> <p>All other algorithms remain enabled, including those that FIPS may normally not allow, such as ecdaa and ecschnorr and others. The list of disabled algorithms will be extended in the future when FIPS mode on the host disables more algorithms. Since in this case swtpm may add Attributes to the profile that require a certain StateFormatLevel, it is recommended to omit the StateFormatLevel field from the profile.</p>
<p>To see the list of algorithms that are supported and can be disabled, one may use <i>swtpm</i> as follows.</p>

<pre>    $ swtpm socket --tpmstate dir=./ --tpm2 --print-info 0x08 | jq
    {
      &quot;RuntimeAlgorithms&quot;: {
        &quot;Implemented&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,\
                        hmac,aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,\
                        sha384,sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,\
                        ecdh,ecdaa,sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,\
                        kdf1-sp800-108,ecc,ecc-min-size=192,ecc-nist,ecc-bn,\
                        ecc-nist-p192,ecc-nist-p224,ecc-nist-p256,\
                        ecc-nist-p384,ecc-nist-p521,ecc-bn-p256,ecc-bn-p638,\
                        ecc-sm2-p256,symcipher,camellia,camellia-min-size=128,\
                        cmac,ctr,ofb,cbc,cfb,ecb&quot;,
        &quot;CanBeDisabled&quot;: &quot;tdes,sha1,sha512,rsassa,rsaes,rsapss,ecmqv,\
                          ecc-nist-p192,ecc-nist-p224,ecc-nist-p521,\
                          ecc-bn-p256,ecc-bn-p638,ecc-sm2-p256,camellia,cmac,\
                          ctr,ofb,cbc,ecb&quot;,
        &quot;Enabled&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,hmac,\
                    aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,sha384,\
                    sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,ecdh,ecdaa,sm2,\
                    ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,kdf1-sp800-108,ecc,\
                    ecc-min-size=192,ecc-nist,ecc-bn,symcipher,camellia,\
                    camellia-min-size=128,cmac,ctr,ofb,cbc,cfb,ecb&quot;,
        &quot;Disabled&quot;: &quot;&quot;
      }
    }
</pre>
<p>To see the list of supported commands:</p>

<pre>    $ swtpm socket --tpmstate dir=./ --tpm2 --print-info 0x10 | jq
    {
      &quot;RuntimeCommands&quot;: {
        &quot;Implemented&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,\
                        0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,\
                        0x17a-0x193,0x197,0x199-0x19c&quot;,
        &quot;CanBeDisabled&quot;: &quot;0x11f,0x121-0x122,0x124-0x128,0x12a,0x12c-0x12e,\
                          0x130,0x132-0x13b,0x13d-0x140,0x142,0x146-0x147,\
                          0x149-0x14d,0x14f-0x152,0x154-0x155,0x159,0x15b,\
                          0x15d-0x15e,0x160-0x164,0x167-0x168,0x16a-0x172,\
                          0x174,0x177-0x178,0x17b,0x17f-0x181,0x183-0x184,\
                          0x187-0x193,0x197,0x199-0x19c&quot;,
        &quot;Enabled&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,\
                    0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,\
                    0x17a-0x193,0x197,0x199-0x19c&quot;,
        &quot;Disabled&quot;: &quot;&quot;
      }
    }
</pre>
<p>To see the list of supported attributes:</p>

<pre>    $ swtpm socket --tpmstate dir=./ --tpm2 --print-info 0x80 | jq
    {
      &quot;RuntimeAttributes&quot;: {
        &quot;Implemented&quot;: &quot;no-unpadded-encryption,no-sha1-signing,\
                        no-sha1-verification,no-sha1-hmac-creation,\
                        no-sha1-hmac-verification,no-sha1-hmac,fips-host&quot;,
        &quot;CanBeDisabled&quot;: &quot;no-unpadded-encryption,no-sha1-signing,\
                          no-sha1-verification,no-sha1-hmac-creation,\
                          no-sha1-hmac-verification,no-sha1-hmac,fips-host&quot;,
        &quot;Enabled&quot;: &quot;no-unpadded-encryption,no-sha1-signing,\
                    no-sha1-verification,no-sha1-hmac&quot;,
        &quot;Disabled&quot;: &quot;no-sha1-hmac-creation,no-sha1-hmac-verification,fips-host&quot;
      }
    }
</pre>
<p>The above attributes may be added to a profile under an &quot;Attributes&quot; map entry, which is similar to the &quot;Algorithms&quot; and &quot;Commands&quot; entries.</p>
<p>To see the list of available profiles:</p>

<pre>    $ swtpm socket --tpm2 --print-info 0x40 | jq
    {
      &quot;AvailableProfiles&quot;: [
        {
          &quot;Name&quot;: &quot;default-v1&quot;,
          &quot;StateFormatLevel&quot;: 4,
          &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,\
                       0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,\
                       0x17a-0x193,0x197,0x199-0x19a&quot;,
          &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,\
                         hmac,aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,\
                         sha384,sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,\
                         ecdh,ecdaa,sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,\
                         kdf1-sp800-108,ecc,ecc-min-size=192,ecc-nist,ecc-bn,\
                         symcipher,camellia,camellia-min-size=128,cmac,ctr,\
                         ofb,cbc,cfb,ecb&quot;,
          &quot;Description&quot;: &quot;This profile enables all currently supported \
                          commands and algorithms. It is applied when the \
                          user chooses no profile.&quot;
        },
        {
          &quot;Name&quot;: &quot;null&quot;,
          &quot;StateFormatLevel&quot;: 1,
          &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,\
                       0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,\
                       0x17a-0x193,0x197&quot;,
          &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,\
                         hmac,aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,\
                         sha384,sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,\
                         ecdh,ecdaa,sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,\
                         kdf1-sp800-108,ecc,ecc-min-size=192,ecc-nist,ecc-bn,\
                         symcipher,camellia,camellia-min-size=128,cmac,ctr,\
                         ofb,cbc,cfb,ecb&quot;,
          &quot;Description&quot;: &quot;The profile enables the commands and algorithms \
                          that were enabled in libtpms v0.9. This profile is \
                          automatically used when the state does not have a \
                          profile, for example when it was created by \
                          libtpms v0.9 or before.&quot;
        },
        {
          &quot;Name&quot;: &quot;custom&quot;,
          &quot;StateFormatLevel&quot;: 2,
          &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,\
                       0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,\
                       0x17a-0x193,0x197&quot;,
          &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,\
                         hmac,aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,\
                         sha384,sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,\
                         ecdh,ecdaa,sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,\
                         kdf1-sp800-108,ecc,ecc-min-size=192,ecc-nist,ecc-bn,\
                         ecc-sm2-p256,symcipher,camellia,\
                         camellia-min-size=128,cmac,ctr,ofb,cbc,cfb,ecb&quot;,
          &quot;Description&quot;: &quot;This profile allows customization of enabled \
                          algorithms and commands. This profile requires at \
                          least libtpms v0.10.&quot;
        }
      ]
    }
</pre>
<p>To see the current active profile querying swtpm listening for control message on port 2322:</p>

<pre>    $ swtpm_ioctl --tcp :2322 --info 0x20 | jq
    {
      &quot;ActiveProfile&quot;: {
        &quot;Name&quot;: &quot;default-v1&quot;,
        &quot;StateFormatLevel&quot;: 4,
        &quot;Commands&quot;: &quot;0x11f-0x122,0x124-0x12e,0x130-0x140,0x142-0x159,\
                     0x15b-0x15e,0x160-0x165,0x167-0x174,0x176-0x178,\
                     0x17a-0x193,0x197,0x199-0x19a&quot;,
        &quot;Algorithms&quot;: &quot;rsa,rsa-min-size=1024,tdes,tdes-min-size=128,sha1,\
                       hmac,aes,aes-min-size=128,mgf1,keyedhash,xor,sha256,\
                       sha384,sha512,null,rsassa,rsaes,rsapss,oaep,ecdsa,\
                       ecdh,ecdaa,sm2,ecschnorr,ecmqv,kdf1-sp800-56a,kdf2,\
                       kdf1-sp800-108,ecc,ecc-min-size=192,ecc-nist,ecc-bn,\
                       symcipher,camellia,camellia-min-size=128,cmac,ctr,\
                       ofb,cbc,cfb,ecb&quot;,
        &quot;Description&quot;: &quot;This profile enables all currently supported \
                        commands and algorithms. It is applied when the \
                        user chooses no profile.&quot;
      }
    }
</pre>
<p>The only profile that a user may modify is the 'custom' profile. Here a user may choose to disable algorithms, commands, and attributes that are allowed to be disabled. To avoid failing TPM 2 applications, care must be taken that none of them relies on disabled commands or algorithms.</p> <dl> 
<dt><b>--print-profiles</b> (since v0.10)</dt> 
<dd>Display the profiles supported by libtpms. Use with <i>--tpm2</i> option.</dd> 
<dt><b>--print-info</b> (since v0.10)</dt> 
<dd>Display information about the TPM from libtpms TPMLIB_GetInfo call and exit. Use the <i>--tpm2</i> option for information about TPM 2. If the <i>--tpmstate</i> option is also provided then the output will show information about the profile as well. Note that with this option a TPM state may be created if none existed before. <p>The following values can be provided. All of the values can be or'ed (or added) together to get information about all of them in one query.</p> </dd>
</dl> <ul> <li>0x1: information about the specification the TPM implementation followed</li> <li>0x2: information about the manufacturer, model and version of the TPM</li> <li>0x4: lists supported RSA and Camellia key sizes</li> <li>0x8: describes supported and enabled algorithms</li> <li>0x10: describes supported and enabled commands</li> <li>0x20: describes the active profile</li> <li>0x40: lists all built-in profiles</li> <li>0x80: describes supported attributes</li>
</ul> 
<dl> 
<dt><b>-h|--help</b></dt> 
<dd>Display usage info.</dd>
</dl> <h2>NOTES</h2>
<p>If a TPM 2 is used, the user is typically required to send a <b>TPM2_Shutdown()</b> command to a TPM 2 to avoid possibly increasing the TPM_PT_LOCKOUT_COUNTER that may lead to a dictionary attack (DA) lockout upon next startup (<b>TPM2_Startup()</b>) of the TPM 2. Whether the TPM_PT_LOCKOUT_COUNTER is increased depends on previous commands sent to the TPM 2 as well as internal state of the TPM 2. One example that will trigger the counter to increase is the omission of a password when trying to access a password-protected object or NVRAM location that has the DA attribute set, followed by termination of swtpm without sending <b>TPM2_Shutdown()</b>. To avoid a DA lockout swtpm will make a best-effort and send a TPM2_Shutdown(SU_STATE) or TPM2_Shutdown(SU_CLEAR) if found necessary.</p> <h2>SEE ALSO</h2>
<p><b>swtpm_bios</b>, <b>swtpm_cuse</b></p>
