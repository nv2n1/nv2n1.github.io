---
title: "decrypt-dbeaver-configuration(1)"
name: "decrypt-dbeaver-configuration"
section: "1"
letter: "d"
url: "/docs/linux/man/1-decrypt-dbeaver-configuration/"
description: "decrypt-dbeaver-configuration – Decrypt DBeaver Credentials Configuration File"
---

<p><code>decrypt-dbeaver-configuration</code> – Decrypt DBeaver Credentials Configuration File</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>decrypt-dbeaver-configuration <var>encrypted_dbeaver_credentials_config_json</var> <var>plain_dbeaver_credentials_config_json</var></code></td> <td></td> </tr>
</table><table> <tr> <td><code>decrypt-dbeaver-configuration</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>decrypt-dbeaver-configuration</code></td> <td>[<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>decrypt-dbeaver-configuration</code> decrypts an encrypted DBeaver credentials configuration file. &quot;-&quot; can be used as placeholder for /dev/stdin, to read the input file from standard input. &quot;-&quot; can be used as placeholder for /dev/stdout, to write the output file to standard output.</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt><var>encrypted_dbeaver_credentials_config_json</var></dt> 
<dd>The input encrypted DBeaver credentials configuration JSON file, or &quot;-&quot; for /dev/stdin.</dd> 
<dt><var>plain_dbeaver_credentials_config_json</var></dt> 
<dd>The output plain-text DBeaver credentials configuration JSON file, or &quot;-&quot; for /dev/stdout.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command help.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>decrypt-dbeaver-configuration</code> tool exits with 0 on success, and &gt;0 in case of an error.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>decrypt-dbeaver-configuration $DBEAVER_DIR/credentials-config.json /dev/stdout</dt> <dd style="width: auto;"> </dd> 
<dt>decrypt-dbeaver-configuration $DBEAVER_DIR/credentials-config.json -</dt> <dd style="width: auto;"> </dd> 
<dt>decrypt-dbeaver-configuration $DBEAVER_DIR/credentials-config.json plaintext-credentials-config.json</dt> <dd style="width: auto;"> </dd> 
<dt>decrypt-dbeaver-configuration --version</dt> <dd style="width: auto;"> </dd> 
<dt>decrypt-dbeaver-configuration -h</dt> <dd style="width: auto;"> </dd>
</dl> <h2>NOTES</h2>
<p>This program is part of HiPerConTracer. The latest version of HiPerConTracer can be found on the HiPerConTracer Homepage at <a href="https://www.nntb.no/~dreibh/hipercontracer/">HiPerConTracer Homepage</a>.</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz, <a href="https://www.nntb.no/~dreibh">Homepage</a></p>
