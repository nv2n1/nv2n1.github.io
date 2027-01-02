---
title: "virt-fw-vars(1)"
name: "virt-fw-vars"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-fw-vars/"
description: "virt-fw-vars – Print and modify EFI variable stores."
---

<p>virt-fw-vars – Print and modify EFI variable stores.</p> <h2>DESCRIPTION</h2>
<p>The virt-fw-vars utility can print and modify UEFI variable stores. Supported formats are standard edk2 (as used by ovmf and armvirt) and aws.</p>
<p>usage: virt-fw-vars [-h] [-l LEVEL] [-i FILE] [--inplace FILE]</p>
<dl> 
<dt>[--extract-certs] [-d VAR] [--set-true VAR]</dt> 
<dd>[--set-false VAR] [--set-json FILE] [--set-boot-uri LINK] [--append-boot-filepath FILE] [--set-shim-debug] [--set-shim-verbose] [--set-fallback-verbose] [--set-fallback-no-reboot] [--set-sbat-level FILE] [--set-pk GUID FILE] [--add-kek GUID FILE] [--add-db GUID FILE] [--add-db-hash GUID HASH] [--set-dbx FILE] [--add-dbx FILE] [--add-dbx-cert GUID FILE] [--add-dbx-hash GUID HASH] [--add-mok GUID FILE] [--add-mok-hash GUID HASH] [--enroll-redhat] [--enroll-microsoft] [--enroll-cert CERT] [--enroll-generate CN] [--enroll-mgmt] [--no-microsoft] [--microsoft-db {none,win11,win23,win+rom23,uefi11,uefi23,uefi+rom23,redhat,redhat+rom,all}] [--microsoft-kek {none,2011,2023,all}] [--distro-keys DISTRO] [--distro-list] [--sb] [-p] [-v] [--hashes] [-x] [-o FILE] [--output-aws FILE] [--output-json FILE] [--output-auth DIR]</dd>
</dl>
<p>Print and modify EFI variable stores.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b>, <b>--loglevel</b> LEVEL</dt> 
<dd>set loglevel to LEVEL</dd> 
<dt><b>-i</b>, <b>--input</b> FILE</dt> 
<dd>read edk2 or aws vars from FILE</dd> 
<dt><b>--inplace</b>, <b>--in-place</b> FILE</dt> 
<dd>modify FILE in place</dd> 
<dt><b>--extract-certs</b></dt> 
<dd>extract all certificates</dd>
</dl> <h3>Variable options:</h3>
<dl> 
<dt><b>-d</b>, <b>--delete</b> VAR</dt> 
<dd>delete variable VAR, can be specified multiple times</dd> 
<dt><b>--set-true</b> VAR</dt> 
<dd>set variable VAR to true, can be specified multiple times</dd> 
<dt><b>--set-false</b> VAR</dt> 
<dd>set variable VAR to false, can be specified multiple times</dd> 
<dt><b>--set-json</b> FILE</dt> 
<dd>set variables from json dump FILE</dd>
</dl> <h3>Boot configuration:</h3>
<dl> 
<dt><b>--set-boot-uri</b> LINK</dt> 
<dd>set network boot uri to LINK (once, using BootNext)</dd> 
<dt><b>--append-boot-filepath</b> FILE</dt> 
<dd>append boot entry for FILE (permanent, using BootOrder)</dd>
</dl> <h3>shim.efi configuration:</h3>
<dl> 
<dt><b>--set-shim-debug</b></dt> 
<dd>enable shim.efi debugging (pause for debugger attach)</dd> 
<dt><b>--set-shim-verbose</b></dt> 
<dd>enable shim.efi verbose messages</dd> 
<dt><b>--set-fallback-verbose</b></dt> 
<dd>enable fallback.efi verbose messages</dd> 
<dt><b>--set-fallback-no-reboot</b></dt> 
<dd>disable rebooting for fallback.efi</dd> 
<dt><b>--set-sbat-level</b> FILE</dt> 
<dd>set SbatLevel variable</dd>
</dl> <h3>Secure boot setup options:</h3>
<dl> 
<dt><b>--set-pk</b>, <b>--set-pk-cert</b> GUID FILE</dt> 
<dd>set PK to x509 cert, loaded in pem or der format from FILE and with owner GUID</dd> 
<dt><b>--add-kek</b>, <b>--add-kek-cert</b> GUID FILE</dt> 
<dd>add x509 cert to KEK, loaded in pem or der format from FILE and with owner GUID, can be specified multiple times</dd> 
<dt><b>--add-db</b>, <b>--add-db-cert</b> GUID FILE</dt> 
<dd>add x509 cert to db, loaded in pem or der format from FILE and with owner GUID, can be specified multiple times</dd> 
<dt><b>--add-db-hash</b> GUID HASH</dt> 
<dd>add sha256 HASH to db, with owner GUID, can be specified multiple times</dd> 
<dt><b>--set-dbx</b> FILE</dt> 
<dd>initialize dbx with update from FILE</dd> 
<dt><b>--add-dbx</b> FILE</dt> 
<dd>append dbx update from FILE</dd> 
<dt><b>--add-dbx-cert</b> GUID FILE</dt> 
<dd>add x509 cert to dbx, loaded in pem or der format from FILE and with owner GUID, can be specified multiple times</dd> 
<dt><b>--add-dbx-hash</b> GUID HASH</dt> 
<dd>add sha256 HASH to dbx, with owner GUID, can be specified multiple times</dd> 
<dt><b>--add-mok</b>, <b>--add-mok-cert</b> GUID FILE</dt> 
<dd>add x509 cert to MokList, loaded in pem or der format from FILE and with owner GUID, can be specified multiple times</dd> 
<dt><b>--add-mok-hash</b> GUID HASH</dt> 
<dd>add sha256 HASH to MokList, with owner GUID, can be specified multiple times</dd>
</dl> <h3>Secure boot convinience shortcuts:</h3>
<dl> 
<dt><b>--enroll-redhat</b></dt> 
<dd>enroll default certificates for redhat platform</dd> 
<dt><b>--enroll-microsoft</b></dt> 
<dd>enroll default certificates for microsoft oem platform</dd> 
<dt><b>--enroll-cert</b> CERT</dt> 
<dd>enroll using specified certificate</dd> 
<dt><b>--enroll-generate</b> CN</dt> 
<dd>enroll using generated cert with given common name</dd> 
<dt><b>--enroll-mgmt</b></dt> 
<dd>enroll using external management guid</dd> 
<dt><b>--no-microsoft</b></dt> 
<dd>same as &quot;--microsoft-db none&quot;</dd> 
<dt><b>--microsoft-db</b>, <b>--profile</b> {none,win11,win23,win+rom23,uefi11,uefi23,uefi+rom23,redhat,redhat+rom,all}</dt> 
<dd>choose microsoft db keys to enroll</dd> 
<dt><b>--microsoft-kek</b> {none,2011,2023,all}</dt> 
<dd>choose microsoft KEK keys to enroll</dd> 
<dt><b>--distro-keys</b> DISTRO</dt> 
<dd>add ca keys for DISTRO</dd> 
<dt><b>--distro-list</b></dt> 
<dd>list known distros</dd> 
<dt><b>--sb</b>, <b>--secure-boot</b></dt> 
<dd>enable secure boot mode</dd>
</dl> <h3>Print options:</h3>
<dl> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>print varstore</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print varstore verbosely</dd> 
<dt><b>--hashes</b></dt> 
<dd>print signature db sha256 hashes</dd> 
<dt><b>-x</b>, <b>--hexdump</b></dt> 
<dd>print variable hexdumps</dd>
</dl> <h3>Output options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b> FILE</dt> 
<dd>write edk2 or aws vars to FILE, using the same format the <b>--input</b> FILE has.</dd> 
<dt><b>--output-aws</b> FILE</dt> 
<dd>write aws vars to FILE</dd> 
<dt><b>--output-json</b> FILE</dt> 
<dd>write json dump to FILE</dd> 
<dt><b>--output-auth</b> DIR</dt> 
<dd>write *.auth files to DIR</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print variable store.</dt> 
<dd>virt-fw-vars --input ${guest}_VARS.fd \ <br/> --print --verbose  </dd> 
<dt>Enroll default (microsoft) secure boot certificates</dt> 
<dd>virt-fw-vars --input OVMF_VARS.fd \ <br/> --output OVMF_VARS.secboot.fd \ <br/> --enroll-redhat \ <br/> --secure-boot</dd>
</dl> <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
