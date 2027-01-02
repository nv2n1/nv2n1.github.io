---
title: "virt-fw-sigdb(1)"
name: "virt-fw-sigdb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-fw-sigdb/"
description: "virt-fw-sigdb – print and edit efi sigdb files"
---

<p>virt-fw-sigdb – print and edit efi sigdb files</p> <h2>DESCRIPTION</h2>
<p>The virt-fw-sigdb utility can create, modify and print EFI signature databases. This is the format used by UEFI firmware to store lists of certificates and authenticode hashes for binaries in EFI variables like 'PK', 'KEK', 'db' and 'dbx'.</p>
<p>Usually signature databases are embedded in EFI variable stores, so for most use cases you'll probably should check out the virt-fw-vars(1) utility instead of this.</p>
<p>The exception to this rule is the list of root CA certificates for TLS connections which can be passed from the host via qemu to OVMF using the etc/edk2/https/cacerts fw_cfg file.</p>
<p>usage: virt-fw-sigdb [-h] [-i FILE] [-o FILE] [--add-cert GUID FILE]</p>
<dl> 
 
<dd>[--add-hash GUID HASH] [-x] [-p]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--input</b> FILE</dt> 
<dd>read efi sigdb FILE</dd> 
<dt><b>-o</b>, <b>--output</b> FILE</dt> 
<dd>write efi sigdb FILE.</dd> 
<dt><b>--add-cert</b> GUID FILE</dt> 
<dd>add x509 cert to sigdb, loaded in pem format from FILE and with owner GUID, can be specified multiple times</dd> 
<dt><b>--add-hash</b> GUID HASH</dt> 
<dd>add sha256 hash to sigdb, with owner GUID, can be specified multiple times</dd> 
<dt><b>-x</b>, <b>--extract</b></dt> 
<dd>extract certificates</dd> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>print sigdb</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Print system root CA database</dt> 
<dd>virt-fw-sigdb --print \ <br/> --input /etc/pki/ca-trust/extracted/edk2/cacerts.bin</dd>
</dl> <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
