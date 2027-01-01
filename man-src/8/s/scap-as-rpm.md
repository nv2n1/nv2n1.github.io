---
title: "scap-as-rpm(8)"
name: "scap-as-rpm"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scap-as-rpm/"
description: "scap-as-rpm – takes given SCAP input(s) and packs them in an RPM package"
---

<p>scap-as-rpm – takes given SCAP input(s) and packs them in an RPM package</p> <h2>DESCRIPTION</h2>
<p>usage: scap-as-rpm [-h] [--pkg-name PKG_NAME] [--pkg-version PKG_VERSION]</p>
<dl> 
 
<dd>[--pkg-release PKG_RELEASE] [--pkg-summary PKG_SUMMARY] [--pkg-license PKG_LICENSE] [--pkg-scap-location PKG_SCAP_LOCATION] [--rpm-destination RPM_DESTINATION] [--srpm-destination SRPM_DESTINATION] FILE [FILE ...]</dd>
</dl>
<p>Takes given SCAP input(s) and makes an RPM package that contains them. The result RPM can be installed using # yum install ./package-name-1-1.rpm which will put the contents into <i>/usr/share/xml/scap</i>. No dependency on OpenSCAP is enforced in the output package, so you can use any SCAP-capable scanner to evaluate the content.</p> <h3>positional arguments:</h3>
<dl> 
<dt>FILE</dt> 
<dd>List of files that should be put into the result package. These should be SCAP XML files but such requirement is not enforced.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>--pkg-name</b> PKG_NAME</dt> 
<dd>Name of the RPM package, if none is provided, the basename of the first SCAP input is used. Ex.: xyzsecurity-guide</dd> 
<dt><b>--pkg-version</b> PKG_VERSION</dt> 
 
<dt><b>--pkg-release</b> PKG_RELEASE</dt> 
 
<dt><b>--pkg-summary</b> PKG_SUMMARY</dt> 
<dd>Optional short description of the package.</dd> 
<dt><b>--pkg-license</b> PKG_LICENSE</dt> 
<dd>Short name of the license that you want to publish the package under. Ex.: GPLv2+, BSD, ...</dd> 
<dt><b>--pkg-scap-location</b> PKG_SCAP_LOCATION</dt> 
<dd>Folder where SCAP files are supposed to be installed. Each package will have its own folder inside this folder. RPM variables can be used and will be expanded as usual. It is recommended to keep the default settings.</dd> 
<dt><b>--rpm-destination</b> RPM_DESTINATION</dt> 
<dd>The folder (absolute or relative to CWD) where the result RPM shall be saved.</dd> 
<dt><b>--srpm-destination</b> SRPM_DESTINATION</dt> 
<dd>The folder (absolute or relative to CWD) where the result SRPM shall be saved.</dd>
</dl>
