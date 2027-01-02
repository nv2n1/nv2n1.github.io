---
title: "File::KDBX::Constants(3)"
name: "file-kdbx-constants"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-constants/"
description: "File::KDBX::Constants – All the KDBX-related constants you could ever want"
---

<p>File::KDBX::Constants – All the KDBX-related constants you could ever want</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Constants qw(:all);
    say KDBX_VERSION_4_1;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides importable constants related to KDBX. Constants can be imported individually or in groups (by tag). The available tags are:</p>
<ul> <li>&quot;:magic&quot;</li> <li>&quot;:version&quot;</li> <li>&quot;:header&quot;</li> <li>&quot;:compression&quot;</li> <li>&quot;:cipher&quot;</li> <li>&quot;:random_stream&quot;</li> <li>&quot;:kdf&quot;</li> <li>&quot;:variant_map&quot;</li> <li>&quot;:inner_header&quot;</li> <li>&quot;:key_file&quot;</li> <li>&quot;:history&quot;</li> <li>&quot;:icon&quot;</li> <li>&quot;:bool&quot;</li> <li>&quot;:time&quot;</li> <li>&quot;:yubikey&quot;</li> <li>&quot;:all&quot; - All of the above</li>
</ul>
<p>View the source of this module to see the constant values (but really you shouldn't care).</p> <h2>FUNCTIONS</h2> <h3>to_header_constant</h3>
<pre>    $constant = to_header_constant($number);
    $constant = to_header_constant($string);
</pre>
<p>Get a header constant from an integer or string value.</p> <h3>to_compression_constant</h3>
<pre>    $constant = to_compression_constant($number);
    $constant = to_compression_constant($string);
</pre>
<p>Get a compression constant from an integer or string value.</p> <h3>to_inner_header_constant</h3>
<pre>    $constant = to_inner_header_constant($number);
    $constant = to_inner_header_constant($string);
</pre>
<p>Get an inner header constant from an integer or string value.</p> <h3>to_icon_constant</h3>
<pre>    $constant = to_icon_constant($number);
    $constant = to_icon_constant($string);
</pre>
<p>Get an icon constant from an integer or string value.</p> <h2>CONSTANTS</h2> <h3>:magic</h3>
<p>Constants related to identifying the file types:</p>
<dl> 
<dt>&quot;KDBX_SIG1&quot;</dt> 
 
<dt>&quot;KDBX_SIG1_FIRST_BYTE&quot;</dt> 
 
<dt>&quot;KDBX_SIG2_1&quot;</dt> 
 
<dt>&quot;KDBX_SIG2_2&quot;</dt> 

</dl> <h3>:version</h3>
<p>Constants related to identifying the format version of a file:</p>
<dl> 
<dt>&quot;KDBX_VERSION_2_0&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_3_0&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_3_1&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_4_0&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_4_1&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_OLDEST&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_LATEST&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_MAJOR_MASK&quot;</dt> 
 
<dt>&quot;KDBX_VERSION_MINOR_MASK&quot;</dt> 

</dl> <h3>:header</h3>
<p>Constants related to parsing and generating KDBX file headers:</p>
<dl> 
<dt>&quot;HEADER_END&quot;</dt> 
 
<dt>&quot;HEADER_COMMENT&quot;</dt> 
 
<dt>&quot;HEADER_CIPHER_ID&quot;</dt> 
 
<dt>&quot;HEADER_COMPRESSION_FLAGS&quot;</dt> 
 
<dt>&quot;HEADER_MASTER_SEED&quot;</dt> 
 
<dt>&quot;HEADER_TRANSFORM_SEED&quot;</dt> 
 
<dt>&quot;HEADER_TRANSFORM_ROUNDS&quot;</dt> 
 
<dt>&quot;HEADER_ENCRYPTION_IV&quot;</dt> 
 
<dt>&quot;HEADER_INNER_RANDOM_STREAM_KEY&quot;</dt> 
 
<dt>&quot;HEADER_STREAM_START_BYTES&quot;</dt> 
 
<dt>&quot;HEADER_INNER_RANDOM_STREAM_ID&quot;</dt> 
 
<dt>&quot;HEADER_KDF_PARAMETERS&quot;</dt> 
 
<dt>&quot;HEADER_PUBLIC_CUSTOM_DATA&quot;</dt> 

</dl> <h3>:compression</h3>
<p>Constants related to identifying the compression state of a file:</p>
<dl> 
<dt>&quot;COMPRESSION_NONE&quot;</dt> 
 
<dt>&quot;COMPRESSION_GZIP&quot;</dt> 

</dl> <h3>:cipher</h3>
<p>Constants related to ciphers:</p>
<dl> 
<dt>&quot;CIPHER_UUID_AES128&quot;</dt> 
 
<dt>&quot;CIPHER_UUID_AES256&quot;</dt> 
 
<dt>&quot;CIPHER_UUID_CHACHA20&quot;</dt> 
 
<dt>&quot;CIPHER_UUID_SALSA20&quot;</dt> 
 
<dt>&quot;CIPHER_UUID_SERPENT&quot;</dt> 
 
<dt>&quot;CIPHER_UUID_TWOFISH&quot;</dt> 

</dl> <h3>:random_stream</h3>
<p>Constants related to memory protection stream ciphers:</p>
<dl> 
<dt>&quot;STREAM_ID_RC4_VARIANT&quot;</dt> 
<dd>This is insecure and not implemented.</dd> 
<dt>&quot;STREAM_ID_SALSA20&quot;</dt> 
 
<dt>&quot;STREAM_ID_CHACHA20&quot;</dt> 
 
<dt>&quot;STREAM_SALSA20_IV&quot;</dt> 

</dl> <h3>:kdf</h3>
<p>Constants related to key derivation functions and configuration:</p>
<dl> 
<dt>&quot;KDF_UUID_AES&quot;</dt> 
 
<dt>&quot;KDF_UUID_AES_CHALLENGE_RESPONSE&quot;</dt> 
<dd>This is what KeePassXC calls &quot;KDF_AES_KDBX4&quot;.</dd> 
<dt>&quot;KDF_UUID_ARGON2D&quot;</dt> 
 
<dt>&quot;KDF_UUID_ARGON2ID&quot;</dt> 
 
<dt>&quot;KDF_PARAM_UUID&quot;</dt> 
 
<dt>&quot;KDF_PARAM_AES_ROUNDS&quot;</dt> 
 
<dt>&quot;KDF_PARAM_AES_SEED&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_SALT&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_PARALLELISM&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_MEMORY&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_ITERATIONS&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_VERSION&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_SECRET&quot;</dt> 
 
<dt>&quot;KDF_PARAM_ARGON2_ASSOCDATA&quot;</dt> 
 
<dt>&quot;KDF_DEFAULT_AES_ROUNDS&quot;</dt> 
 
<dt>&quot;KDF_DEFAULT_ARGON2_ITERATIONS&quot;</dt> 
 
<dt>&quot;KDF_DEFAULT_ARGON2_MEMORY&quot;</dt> 
 
<dt>&quot;KDF_DEFAULT_ARGON2_PARALLELISM&quot;</dt> 
 
<dt>&quot;KDF_DEFAULT_ARGON2_VERSION&quot;</dt> 

</dl> <h3>:variant_map</h3>
<p>Constants related to parsing and generating KDBX4 variant maps:</p>
<dl> 
<dt>&quot;VMAP_VERSION&quot;</dt> 
 
<dt>&quot;VMAP_VERSION_MAJOR_MASK&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_END&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_UINT32&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_UINT64&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_BOOL&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_INT32&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_INT64&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_STRING&quot;</dt> 
 
<dt>&quot;VMAP_TYPE_BYTEARRAY&quot;</dt> 

</dl> <h3>:inner_header</h3>
<p>Constants related to parsing and generating KDBX4 inner headers:</p>
<dl> 
<dt>&quot;INNER_HEADER_END&quot;</dt> 
 
<dt>&quot;INNER_HEADER_INNER_RANDOM_STREAM_ID&quot;</dt> 
 
<dt>&quot;INNER_HEADER_INNER_RANDOM_STREAM_KEY&quot;</dt> 
 
<dt>&quot;INNER_HEADER_BINARY&quot;</dt> 
 
<dt>&quot;INNER_HEADER_BINARY_FLAG_PROTECT&quot;</dt> 

</dl> <h3>:key_file</h3>
<p>Constants related to identifying key file types:</p>
<dl> 
<dt>&quot;KEY_FILE_TYPE_BINARY&quot;</dt> 
 
<dt>&quot;KEY_FILE_TYPE_HASHED&quot;</dt> 
 
<dt>&quot;KEY_FILE_TYPE_HEX&quot;</dt> 
 
<dt>&quot;KEY_FILE_TYPE_XML&quot;</dt> 

</dl> <h3>:history</h3>
<p>Constants for history-related default values:</p>
<dl> 
<dt>&quot;HISTORY_DEFAULT_MAX_AGE&quot;</dt> 
 
<dt>&quot;HISTORY_DEFAULT_MAX_ITEMS&quot;</dt> 
 
<dt>&quot;HISTORY_DEFAULT_MAX_SIZE&quot;</dt> 

</dl> <h3>:iteration</h3>
<p>Constants for searching algorithms.</p>
<dl> 
<dt>&quot;ITERATION_IDS&quot; - Iterative deepening search</dt> 
 
<dt>&quot;ITERATION_BFS&quot; - Breadth-first search</dt> 
 
<dt>&quot;ITERATION_DFS&quot; - Depth-first search</dt> 

</dl> <h3>:icon</h3>
<p>Constants for default icons used by KeePass password safe implementations:</p>
<dl> 
<dt>&quot;ICON_PASSWORD&quot;</dt> 
 
<dt>&quot;ICON_PACKAGE_NETWORK&quot;</dt> 
 
<dt>&quot;ICON_MESSAGEBOX_WARNING&quot;</dt> 
 
<dt>&quot;ICON_SERVER&quot;</dt> 
 
<dt>&quot;ICON_KLIPPER&quot;</dt> 
 
<dt>&quot;ICON_EDU_LANGUAGES&quot;</dt> 
 
<dt>&quot;ICON_KCMDF&quot;</dt> 
 
<dt>&quot;ICON_KATE&quot;</dt> 
 
<dt>&quot;ICON_SOCKET&quot;</dt> 
 
<dt>&quot;ICON_IDENTITY&quot;</dt> 
 
<dt>&quot;ICON_KONTACT&quot;</dt> 
 
<dt>&quot;ICON_CAMERA&quot;</dt> 
 
<dt>&quot;ICON_IRKICKFLASH&quot;</dt> 
 
<dt>&quot;ICON_KGPG_KEY3&quot;</dt> 
 
<dt>&quot;ICON_LAPTOP_POWER&quot;</dt> 
 
<dt>&quot;ICON_SCANNER&quot;</dt> 
 
<dt>&quot;ICON_MOZILLA_FIREBIRD&quot;</dt> 
 
<dt>&quot;ICON_CDROM_UNMOUNT&quot;</dt> 
 
<dt>&quot;ICON_DISPLAY&quot;</dt> 
 
<dt>&quot;ICON_MAIL_GENERIC&quot;</dt> 
 
<dt>&quot;ICON_MISC&quot;</dt> 
 
<dt>&quot;ICON_KORGANIZER&quot;</dt> 
 
<dt>&quot;ICON_ASCII&quot;</dt> 
 
<dt>&quot;ICON_ICONS&quot;</dt> 
 
<dt>&quot;ICON_CONNECT_ESTABLISHED&quot;</dt> 
 
<dt>&quot;ICON_FOLDER_MAIL&quot;</dt> 
 
<dt>&quot;ICON_FILESAVE&quot;</dt> 
 
<dt>&quot;ICON_NFS_UNMOUNT&quot;</dt> 
 
<dt>&quot;ICON_MESSAGE&quot;</dt> 
 
<dt>&quot;ICON_KGPG_TERM&quot;</dt> 
 
<dt>&quot;ICON_KONSOLE&quot;</dt> 
 
<dt>&quot;ICON_FILEPRINT&quot;</dt> 
 
<dt>&quot;ICON_FSVIEW&quot;</dt> 
 
<dt>&quot;ICON_RUN&quot;</dt> 
 
<dt>&quot;ICON_CONFIGURE&quot;</dt> 
 
<dt>&quot;ICON_KRFB&quot;</dt> 
 
<dt>&quot;ICON_ARK&quot;</dt> 
 
<dt>&quot;ICON_KPERCENTAGE&quot;</dt> 
 
<dt>&quot;ICON_SAMBA_UNMOUNT&quot;</dt> 
 
<dt>&quot;ICON_HISTORY&quot;</dt> 
 
<dt>&quot;ICON_MAIL_FIND&quot;</dt> 
 
<dt>&quot;ICON_VECTORGFX&quot;</dt> 
 
<dt>&quot;ICON_KCMMEMORY&quot;</dt> 
 
<dt>&quot;ICON_TRASHCAN_FULL&quot;</dt> 
 
<dt>&quot;ICON_KNOTES&quot;</dt> 
 
<dt>&quot;ICON_CANCEL&quot;</dt> 
 
<dt>&quot;ICON_HELP&quot;</dt> 
 
<dt>&quot;ICON_KPACKAGE&quot;</dt> 
 
<dt>&quot;ICON_FOLDER&quot;</dt> 
 
<dt>&quot;ICON_FOLDER_BLUE_OPEN&quot;</dt> 
 
<dt>&quot;ICON_FOLDER_TAR&quot;</dt> 
 
<dt>&quot;ICON_DECRYPTED&quot;</dt> 
 
<dt>&quot;ICON_ENCRYPTED&quot;</dt> 
 
<dt>&quot;ICON_APPLY&quot;</dt> 
 
<dt>&quot;ICON_SIGNATURE&quot;</dt> 
 
<dt>&quot;ICON_THUMBNAIL&quot;</dt> 
 
<dt>&quot;ICON_KADDRESSBOOK&quot;</dt> 
 
<dt>&quot;ICON_VIEW_TEXT&quot;</dt> 
 
<dt>&quot;ICON_KGPG&quot;</dt> 
 
<dt>&quot;ICON_PACKAGE_DEVELOPMENT&quot;</dt> 
 
<dt>&quot;ICON_KFM_HOME&quot;</dt> 
 
<dt>&quot;ICON_SERVICES&quot;</dt> 
 
<dt>&quot;ICON_TUX&quot;</dt> 
 
<dt>&quot;ICON_FEATHER&quot;</dt> 
 
<dt>&quot;ICON_APPLE&quot;</dt> 
 
<dt>&quot;ICON_W&quot;</dt> 
 
<dt>&quot;ICON_MONEY&quot;</dt> 
 
<dt>&quot;ICON_CERTIFICATE&quot;</dt> 
 
<dt>&quot;ICON_SMARTPHONE&quot;</dt> 

</dl> <h3>:bool</h3>
<p>Boolean values:</p>
<dl> 
<dt>&quot;FALSE&quot;</dt> 
 
<dt>&quot;TRUE&quot;</dt> 

</dl> <h3>:time</h3>
<p>Constants related to time:</p>
<dl> 
<dt>&quot;TIME_SECONDS_AD1_TO_UNIX_EPOCH&quot;</dt> 

</dl> <h3>:yubikey</h3>
<p>Constants related to working with YubiKeys:</p>
<dl> 
<dt>&quot;YUBICO_VID&quot;</dt> 
 
<dt>&quot;YUBIKEY_PID&quot;</dt> 
 
<dt>&quot;NEO_OTP_PID&quot;</dt> 
 
<dt>&quot;NEO_OTP_CCID_PID&quot;</dt> 
 
<dt>&quot;NEO_CCID_PID&quot;</dt> 
 
<dt>&quot;NEO_U2F_PID&quot;</dt> 
 
<dt>&quot;NEO_OTP_U2F_PID&quot;</dt> 
 
<dt>&quot;NEO_U2F_CCID_PID&quot;</dt> 
 
<dt>&quot;NEO_OTP_U2F_CCID_PID&quot;</dt> 
 
<dt>&quot;YK4_OTP_PID&quot;</dt> 
 
<dt>&quot;YK4_U2F_PID&quot;</dt> 
 
<dt>&quot;YK4_OTP_U2F_PID&quot;</dt> 
 
<dt>&quot;YK4_CCID_PID&quot;</dt> 
 
<dt>&quot;YK4_OTP_CCID_PID&quot;</dt> 
 
<dt>&quot;YK4_U2F_CCID_PID&quot;</dt> 
 
<dt>&quot;YK4_OTP_U2F_CCID_PID&quot;</dt> 
 
<dt>&quot;PLUS_U2F_OTP_PID&quot;</dt> 
 
<dt>&quot;ONLYKEY_VID&quot;</dt> 
 
<dt>&quot;ONLYKEY_PID&quot;</dt> 
 
<dt>&quot;YK_EUSBERR&quot;</dt> 
 
<dt>&quot;YK_EWRONGSIZ&quot;</dt> 
 
<dt>&quot;YK_EWRITEERR&quot;</dt> 
 
<dt>&quot;YK_ETIMEOUT&quot;</dt> 
 
<dt>&quot;YK_ENOKEY&quot;</dt> 
 
<dt>&quot;YK_EFIRMWARE&quot;</dt> 
 
<dt>&quot;YK_ENOMEM&quot;</dt> 
 
<dt>&quot;YK_ENOSTATUS&quot;</dt> 
 
<dt>&quot;YK_ENOTYETIMPL&quot;</dt> 
 
<dt>&quot;YK_ECHECKSUM&quot;</dt> 
 
<dt>&quot;YK_EWOULDBLOCK&quot;</dt> 
 
<dt>&quot;YK_EINVALIDCMD&quot;</dt> 
 
<dt>&quot;YK_EMORETHANONE&quot;</dt> 
 
<dt>&quot;YK_ENODATA&quot;</dt> 
 
<dt>&quot;CONFIG1_VALID&quot;</dt> 
 
<dt>&quot;CONFIG2_VALID&quot;</dt> 
 
<dt>&quot;CONFIG1_TOUCH&quot;</dt> 
 
<dt>&quot;CONFIG2_TOUCH&quot;</dt> 
 
<dt>&quot;CONFIG_LED_INV&quot;</dt> 
 
<dt>&quot;CONFIG_STATUS_MASK&quot;</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
