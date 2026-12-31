---
title: "globus-update-certificate-dir(8)"
name: "globus-update-certificate-dir"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-update-certificate-dir/"
description: "globus-update-certificate-dir – Update symlinks in the trusted CA directory"
---

<p>globus-update-certificate-dir – Update symlinks in the trusted CA directory</p> <h2>SYNOPSIS</h2>
<p>globus-update-certificate-dir -help</p><p>globus-update-certificate-dir [-d DIRECTORY]</p><h2>DESCRIPTION</h2>
<p>The <b>globus-update-certificate-dir</b> program creates symlinks between files (CA certificates, certificate revocation lists, signing policy, and certificate request configuration files) using the certificate hash the installed version of OpenSSL uses. OpenSSL 1.0.0 uses a different name hashing algorithm than previous versions, so CA distributions created with older versions of OpenSSL might not be able to locate trusted CAs and related files. Running <b>globus-update-certificate-dir</b> against a trusted CA directory will add symlinks to the files to the hash if needed.</p> <h2>OPTIONS</h2>
<p><b>-help</b></p>
<p>Display a help message to standard output and exit</p>
<p><b>-d </b><b></b><i>DIRECTORY</i></p>
<p>Create links in the trusted CA directory <i>DIRECTORY</i> instead of using the default search path.</p> <h2>ENVIRONMENT</h2>
<p>The following variables affect the execution of <b>globus-update-certificate-dir</b>:</p>
<p><b>X509_CERT_DIR</b></p>
<p>Default trusted certificate directory.</p>
<p><b>HOME</b></p>
<p>Path to the current user’s home directory.</p>
<p><b>GLOBUS_LOCATION</b></p>
<p>Path to the Globus installation.</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2014 University of Chicago</p>
