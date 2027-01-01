---
title: "nvme_cmd_format_ses(2)"
name: "nvme_cmd_format_ses"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_format_ses/"
description: "enum nvme_cmd_format_ses – Format NVM – Secure Erase Settings"
---

<p>enum nvme_cmd_format_ses – Format NVM - Secure Erase Settings</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmd_format_ses { NVME_FORMAT_SES_NONE , NVME_FORMAT_SES_USER_DATA_ERASE , NVME_FORMAT_SES_CRYPTO_ERASE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FORMAT_SES_NONE</dt> 
<dd>No secure erase operation requested.</dd> 
<dt>NVME_FORMAT_SES_USER_DATA_ERASE</dt> 
<dd>User Data Erase: All user data shall be erased, contents of the user data after the erase is indeterminate (e.g. the user data may be zero filled, one filled, etc.). If a User Data Erase is requested and all affected user data is encrypted, then the controller is allowed to use a cryptographic erase to perform the requested User Data Erase.</dd> 
<dt>NVME_FORMAT_SES_CRYPTO_ERASE</dt> 
<dd>Cryptographic Erase: All user data shall be erased cryptographically. This is accomplished by deleting the encryption key.</dd>
</dl>
