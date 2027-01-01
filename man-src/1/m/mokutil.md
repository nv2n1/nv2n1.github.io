---

title: "mokutil(1)"
name: "mokutil"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mokutil/"
description: "mokutil – utility to manipulate machine owner keys"
---

<p>mokutil – utility to manipulate machine owner keys</p>
 <h2>SYNOPSIS</h2>
<pre><code>mokutil [--list-enrolled | -l]
([--mokx | -X])
mokutil [--list-new | -N]
([--mokx | -X])
mokutil [--list-delete | -D]
([--mokx | -X])
mokutil [--import keylist| -i keylist]
([--hash-file hashfile | -f hashfile] | [--root-pw | -P] |
[--mokx | -X] | [--ca-check] | [--ignore-keyring])
mokutil [--delete keylist | -d keylist]
([--hash-file hashfile | -f hashfile] | [--root-pw | -P] |
[--mokx |- X])
mokutil [--revoke-import]
([--mokx | -X])
mokutil [--revoke-delete]
([--mokx | -X])
mokutil [--export | -x]
mokutil [--password | -p]
([--hash-file hashfile | -f hashfile] | [--root-pw | -P])
mokutil [--clear-password | -c]
mokutil [--disable-validation]
mokutil [--enable-validation]
mokutil [--sb-state]
mokutil [--test-key keyfile | -t keyfile]
([--mokx | -X] | [--ca-check] | [--ignore-keyring])
mokutil [--reset]
([--hash-file hashfile | -f hashfile] | [--root-pw | -P] |
[--mok | -X])
mokutil [--generate-hash=password | -gpassword]
mokutil [--ignore-db]
mokutil [--use-db]
mokutil [--import-hash hash]
([--hash-file hashfile | -f hashfile] | [--root-pw | -P] |
[--mokx | -X])
mokutil [--delete-hash hash]
([--hash-file hashfile | -f hashfile] | [--root-pw | -P] |
[--mokx | -X])
mokutil [--set-verbosity (true | false)]
mokutil [--set-fallback-verbosity (true | false)]
mokutil [--set-fallback-noreboot (true | false)]
mokutil [--pk]
mokutil [--kek]
mokutil [--db]
mokutil [--dbx]
mokutil [--list-sbat-revocations]
mokutil [--set-sbat-policy (latest | automatic | delete)]
mokutil [--timeout -1,0..0x7fff]
mokutil [--trust-mok]
mokutil [--untrust-mok]</code></pre><h2>DESCRIPTION</h2>
<p><b>mokutil</b> is a tool to import or delete the machines owner keys (MOK) stored in the database of shim.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-l, --list-enrolled</b></dt> 
<dd>List the keys the already stored in the database</dd> 
<dt><b>-N, --list-new</b></dt> 
<dd>List the keys to be enrolled</dd> 
<dt><b>-D, --list-delete</b></dt> 
<dd>List the keys to be deleted</dd> 
<dt><b>-i, --import</b></dt> 
<dd>Collect the following files and form an enrolling request to shim. The files must be in DER format.</dd> 
<dt><b>-d, --delete</b></dt> 
<dd>Collect the following files and form a deleting request to shim. The files must be in DER format.</dd> 
<dt><b>--revoke-import</b></dt> 
<dd>Revoke the current import request (MokNew)</dd> 
<dt><b>--revoke-delete</b></dt> 
<dd>Revoke the current delete request (MokDel)</dd> 
<dt><b>-x, --export</b></dt> 
<dd>Export the keys stored in MokListRT</dd> 
<dt><b>-p, --password</b></dt> 
<dd>Setup the password for MokManager (MokPW)</dd> 
<dt><b>-c, --clear-password</b></dt> 
<dd>Clear the password for MokManager (MokPW)</dd> 
<dt><b>--disable-validation</b></dt> 
<dd>Disable the validation process in shim</dd> 
<dt><b>--enable-validation</b></dt> 
<dd>Enable the validation process in shim</dd> 
<dt><b>--sb-state</b></dt> 
<dd>Show SecureBoot State</dd> 
<dt><b>-t, --test-key</b></dt> 
<dd>Test if the key is enrolled or not</dd> 
<dt><b>--reset</b></dt> 
<dd>Reset MOK list</dd> 
<dt><b>--generate-hash</b></dt> 
<dd>Generate the password hash</dd> 
<dt><b>--hash-file</b></dt> 
<dd>Use the password hash from a specific file</dd> 
<dt><b>-P, --root-pw</b></dt> 
<dd>Use the root password hash from /etc/shadow</dd> 
<dt><b>--ignore-db</b></dt> 
<dd>Tell shim to not use the keys in db to verify EFI images</dd> 
<dt><b>--use-db</b></dt> 
<dd>Tell shim to use the keys in db to verify EFI images (default)</dd> 
<dt><b>-X, --mokx</b></dt> 
<dd>Manipulate the MOK blacklist (MOKX) instead of the MOK list</dd> 
<dt><b>--import-hash</b></dt> 
<dd>Create an enrolling request for the hash of a key in DER format. Note that this is not the password hash.</dd> 
<dt><b>--delete-hash</b></dt> 
<dd>Create a deleting request for the hash of a key in DER format. Note that this is not the password hash.</dd> 
<dt><b>--set-verbosity</b></dt> 
<dd>Set the SHIM_VERBOSE to make shim more or less verbose</dd> 
<dt><b>--set-fallback-verbosity</b></dt> 
<dd>Set the FALLBACK_VERBOSE to make fallback more or less verbose</dd> 
<dt><b>--set-fallback-noreboot</b></dt> 
<dd>Set the FB_NO_REBOOT to prevent fallback from automatically rebooting the system</dd> 
<dt><b>--pk</b></dt> 
<dd>List the keys in the public Platform Key (PK)</dd> 
<dt><b>--kek</b></dt> 
<dd>List the keys in the Key Exchange Key Signature database (KEK)</dd> 
<dt><b>--db</b></dt> 
<dd>List the keys in the secure boot signature store (db)</dd> 
<dt><b>--dbx</b></dt> 
<dd>List the keys in the secure boot blacklist signature store (dbx)</dd> 
<dt><b>--list-sbat-revocations</b></dt> 
<dd>List the entries in the Secure Boot Advanced Targeting store (SBAT)</dd> 
<dt><b>--set-sbat-policy (</b><i>latest</i> | <i>automatic</i>)</dt> 
<dd>Set the SbatPolicy UEFI Variable to have shim apply either the latest or the automatic SBAT revocations. If UEFI Secure Boot is disabled, then shim will automatically delete SBAT revocations</dd> 
<dt><b>--set-ssp-policy (</b><i>latest</i> | <i>automatic</i> | <i>delete</i>)</dt> 
<dd>Set the SspPolicy UEFI Variable to have shim apply either the latest or the automatic Windows SkuSiPolicy to manage bootmgr revocations. Since these are non-native revocations, shim will not automatically delete them. If this is needed, spp-policy can be set to delete when Secure Boot is disabled. The delete policy is non-persistent.</dd> 
<dt><b>--timeout</b></dt> 
<dd>Set the timeout for MOK prompt</dd> 
<dt><b>--ca-check</b></dt> 
<dd>Check if the CA of the given key is already enrolled or blocked in the key databases.</dd> 
<dt><b>--ignore-keyring</b></dt> 
<dd>Ignore the kernel builtin trusted keys keyring check when enrolling a key into MokList</dd> 
<dt><b>--trust-mok</b></dt> 
<dd>Trust MOK keys within the kernel keyring</dd> 
<dt><b>--untrust-mok</b></dt> 
<dd>Do not trust MOK keys within the kernel keyring</dd>
</dl>
