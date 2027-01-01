---
title: "mdecrypt(1)"
name: "mdecrypt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdecrypt/"
description: "crypt, mcrypt, mdecrypt – encrypt or decrypt files"
---

<p>crypt, mcrypt, mdecrypt – encrypt or decrypt files</p> <h2>SYNOPSIS</h2>
<p>mcrypt [ -dLFubhvrzp ] [-a algorithm] [-c config_file] [-m mode] [-s keysize] [-o keymode] [-k key1 key2 ...] [-f keyfile] [ filename ... ]</p><p>mdecrypt [ -LFusbhvzp ] [-a algorithm] [-c config_file] [-m mode] [-s keysize] [-o keymode] [-k key1 key2 ...] [-f keyfile] [ filename ... ]</p><h2>DESCRIPTION</h2>
<p><i>Mcrypt</i> is a simple crypting program, a replacement for the old unix <i>crypt</i>(1)<i>.</i> When encrypting or decrypting a file, a new file is created with the extension <b>.nc</b> and mode 0600. The new file keeps the modification date of the original. The original file may be deleted by specifying the -u parameter. If no files are specified, the standard input is encrypted to the standard output.</p>
<p><i>Mcrypt</i> uses all the symmetric algorithms included in libmcrypt.</p>
<p><i>crypt</i> is a small shell wrapper around <i>mcrypt</i> to emulate the old unix crypt command. For more information run crypt --help !</p>
 <h2>HINTS</h2>
<p>By default, <i>mcrypt</i> , when one of these algorithms is specified, prompts something like: <br/> Enter passphrase: ... <br/> You should then enter a passphrase long enough (512 characters is the maximum length). Now in order to encrypt the file, The passphrase is transformed using the specified (or the default) key generation algorithm, and a random salt. The produced value is then used as the key, which is fed to the algorithm.</p>
<p><b>Algorithm Vulnerability:</b> Most algorithms today are designed to resist in specific attacks. None of them is proved not to be vulnerable to some kind of attack not as yet known.</p>
<p><b>Compression:</b> By compressing your data before encryption you gain both in efficiency (faster encryption) and safety of your data (language redundancy is removed). A drawback is that most compression programs will add specific headers in the compressed file, thus making known plaintext attacks easier. Compression after encryption is useless and may result to compressed files with longer size than the original.</p>
<p><b>Error Recovery:</b> There is some error recovery in mcrypt. If bytes are removed or lost from the file or stream in ECB, CBC and OFB modes, are impossible to recover, although CFB mode will recover. If some bytes are altered then a full block of plaintext is affected in ECB mode, two blocks in CBC and CFB modes, but only the corresponding byte in OFB mode. Mcrypt uses a 32 bit CRC to check for errors in the encrypted files.</p>
<p><b>Extra security:</b> For the very paranoid, if mcrypt is executed with superuser privileges it ensures that no important data (keys etc.) are written to disk, as swap etc. Keep in mind that mcrypt was not designed to be a setuid program, so you shouldn't make it one.</p>
<p>Do not rely on the fact that an algorithm has a large key size, try to use long passphrases and try to make them unpredictable.</p>
<p>All the block algorithms above support these modes of encryption:</p>
<p><b>ECB:</b> The Electronic CodeBook mode. It is the simplest mode to use with a block cipher. Encrypts each block independently.</p>
<p><b>CBC:</b> The Cipher Block Chaining mode. It is better than ECB since the plaintext is XOR'ed with the previous ciphertext. A random block is placed as the first block so the same block or messages always encrypt to something different. (This is the default mode)</p>
<p><b>CFB:</b> The Cipher-Feedback Mode (in 8bit). This is a self-synchronizing stream cipher implemented from a block cipher.</p>
<p><b>OFB:</b> The Output-Feedback Mode (in 8bit). This is a synchronous stream cipher implemented from a block cipher. It is intended for use in noisy lines, because corrupted ciphertext blocks do not corrupt the plaintext blocks that follow. Insecure when used to encrypt large amounts of data, so I recommend against using it.</p>
<p><b>nOFB:</b> The Output-Feedback Mode (in nbit). n Is the size of the block of the algorithm. This is a synchronous stream cipher implemented from a block cipher. It is intended for use in noisy lines, because corrupted ciphertext blocks do not corrupt the plaintext blocks that follow.</p>

<p>Encrypted files can be restored to their original form using <i>mcrypt -d</i> or <i>mdecrypt</i></p>
<p><i>mdecrypt</i> takes a list of files on its command line and creates a new file for each file whose name ends with .nc by removing the &quot;.nc&quot; or by adding &quot;.dc&quot; to the end of the file name if .nc is not in the encrypted file's name.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-F --force</b></dt> 
<dd>Force output on standard output or input from stdin if that is a terminal. By default mcrypt will not output encrypted data to terminal, nor read encrypted data from it.</dd> 
<dt><b>-z --gzip</b></dt> 
<dd>Use gzip (if it exists in your system) to compress files before encryption. If specified at decryption time it will decompress these files.</dd> 
<dt><b>-p --bzip2</b></dt> 
<dd>Use bzip2 (if it exists in your system) to compress files before encryption. If specified at decryption time it will decompress these files.</dd> 
<dt><b> --openpgp-z INT</b></dt> 
<dd>This option will enable compression in OpenPGP (RFC2440) encrypted files.</dd> 
<dt><b>-d --decrypt</b></dt> 
<dd>Decrypt.</dd> 
<dt><b> --help</b></dt> 
<dd>Display a help screen and quit.</dd> 
<dt><b>-v --version</b></dt> 
<dd>Version. Display the version number and quit.</dd> 
<dt><b>-L --license</b></dt> 
<dd>Display the <i>mcrypt's</i> license and quit.</dd> 
<dt><b>-o --keymode MODE</b></dt> 
<dd>MODE may be one of the keymodes listed by the --list-keymodes parameter. It actually is the conversion to the key before it is fed to the algorithm. It is recommended to leave it as is, if you do not know what it is. However if you still want to use this option, you might want to use the 'hex' mode which allows you to specify the key in hex (and no conversion will by applied).</dd> 
<dt><b>-h --hash HASH_ALGORITHM</b></dt> 
<dd>HASH_ALGORITHM may be one of the algorithms listed by the --list-hash parameter. This is the digest that will be appended to the file to be encrypted, in order to detect file corruption. The default is the CRC32 checksum.</dd> 
<dt><b>-s --keysize SIZE</b></dt> 
<dd>SIZE is the algorithm's key size in bytes (not the size of the passphrase). It defaults to the maximum key supported by the algorithm. The maximum key sizes of the algorithms may be obtained by the --list parameter. It is safe not to touch this.</dd> 
<dt><b>-g --openpgp</b></dt> 
<dd>This option will make mcrypt to use the OpenPGP (RFC2440) file format for encrypted files. This will make files encrypted by mcrypt accessible from any OpenPGP compliant application.</dd> 
<dt><b>-b --bare</b></dt> 
<dd>No important information like the algorithm, mode, the bit mode and the crc32 of the original file are written in the encrypted file. The security lies on the algorithm not on obscurity so this is NOT the default. This flag must also be specified when decrypting a bare encrypted file. When the bare flag is specified decryption and encryption are faster. This may be useful when using mcrypt to encrypt a link or something like that.</dd> 
<dt><b>--flush</b></dt> 
<dd>Flushes the output (ciphertext or plaintext) immediately. Useful if mcrypt is used with pipes.</dd> 
<dt><b>--time</b></dt> 
<dd>Prints some timing information (encryption speed etc.)</dd> 
<dt><b>--nodelete</b></dt> 
<dd>When this option is specified mcrypt does not delete the output file, even if decryption failed. This is useful if you want to decrypt a corrupted file.</dd> 
<dt><b>-q --quiet</b></dt> 
<dd>Suppress some not critical warnings.</dd> 
<dt><b>-u --unlink</b></dt> 
<dd>Unlink (delete) the input file if the whole process of encryption/decryption succeeds. This is not the default in order to use an external program to remove sensitive data.</dd> 
<dt><b> --list</b></dt> 
<dd>Lists all the algorithms currently supported.</dd> 
<dt><b> --list-keymodes</b></dt> 
<dd>Lists all the key modes currently supported.</dd> 
<dt><b> --list-hash</b></dt> 
<dd>Lists all the hash algorithms currently supported.</dd> 
<dt><b>-r --random</b></dt> 
<dd>Use /dev/(s)random instead of /dev/urandom. This may need some key input or mouse move to proceed. If your system does not support /dev/random or /dev/urandom, a random gatherer will be used.</dd> 
<dt><b>-k --key KEY1 KEY2 ...</b></dt> 
<dd>Enter the keyword(s) via the command line. The KEY(s) is/are then used as keyword instead of prompting for them. Keep in mind that someone may see the command you are executing and so your keyword(s).</dd> 
<dt><b>-c --config FILE</b></dt> 
<dd>Use the specified configuration file. The default is .mcryptrc in your home directory. The format of the configuration file is the same as the parameters. An example file is: <br/> algorithm safer+ <br/> mode cbc <br/> key a_very_secret_one  </dd> 
<dt><b>-f --keyfile FILE</b></dt> 
<dd>Enter the keyword(s) via a file. One keyword is read per line. The first keyword read is used for the first file, the second for the second file etc. If the keywords are less than the files then the last keyword is used for the remaining. A limitation is that you cannot use the NULL (\0) and the Newline (\n) character in the key. A solution to this problem is to specify the keyword in hex mode.</dd> 
<dt><b>-m --mode MODE</b></dt> 
<dd>Mode of encryption and decryption. These modes are currently supported: ECB, CFB, OFB, nOFB, CBC and STREAM. CBC is the default. Unless the bare flag is specified there is no need to specify these modes for decryption. For stream algorithms (like WAKE) mode should be STREAM.</dd> 
<dt><b>-a --algorithm ALGORITHM</b></dt> 
<dd>The algorithm used to encrypt and decrypt. Unless the bare flag is specified there is no need to specify these for decryption. <p>The algorithms currently supported are shown with the --list parameter.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>For mcrypt to be compatible with the solaris <i>des</i>(1)<i>,</i> the following parameters are needed: &quot;mcrypt -a des --keymode pkdes --bare --noiv filename&quot;.</p>
<p>For mcrypt to be compatible with the unix <i>crypt</i>(1)<i>,</i> the following parameters are needed: &quot;mcrypt -a enigma --keymode scrypt --bare filename&quot;.</p>
<p>To encrypt a file using a stream algorithm (eg. Arcfour), the following parameters are needed: &quot;mcrypt -a arcfour --mode stream filename&quot;.</p>
 <h2>ENVIRONMENT</h2>
<p>Mcrypt uses the following environment variables:</p>
<p><b>MCRYPT_KEY:</b> to specify the key</p>
<p><b>MCRYPT_ALGO:</b> to specify the algorithm</p>
<p><b>MCRYPT_MODE:</b> to specify the algorithm's mode</p>
<p><b>MCRYPT_KEY_MODE:</b> to specify the key mode</p>
<p>You can use these instead of using the command line (which is insecure), but note that only one key should be used in MCRYPT_KEY.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-des_crypt/">des_crypt</a></b>(3)</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is normally 0; if an error occurs, exit status is something other than 0.</p>
<p>Usage: mcrypt [-dLFubhvrzp] [-f keyfile] [-k key1 key2 ...] [-m mode] [-o keymode] [-a algorithm] [-c config_file] [filename ...] <br/>
</p>
 <h2>AUTHORS</h2>
<p>Version 2.6.0 Copyright (C) 1998,1999,2000,2001,2002 Nikos Mavroyanopoulos (nmav@gnutls.org).</p>
<p>Thanks to all the people who reported problems and suggested various improvements for mcrypt; who are too numerous to cite here.</p>
