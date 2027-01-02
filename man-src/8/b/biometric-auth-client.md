---
title: "biometric-auth-client(8)"
name: "biometric-auth-client"
section: "8"
letter: "b"
url: "/docs/linux/man/8-biometric-auth-client/"
description: "biometric-auth-client – The command line client of the biometric identification framework service"
---

<p>biometric-auth-client – The command line client of the biometric identification framework service</p>
 <h2>SYNOPSIS</h2>
<pre><code>biometric-auth-client [OPTION] BuiltinCommands...</code></pre><h2>DESCRIPTION</h2>
<p><b>biometric-auth-client</b> The command line client of the biometric identification framework service.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Display help message and exit  </dd>
</dl> <h2>BuiltinCommands</h2>
<dl> 
<dt>get-driver-list Get Driver List</dt> 
 
<dt>get-device-list Get Device List</dt> 
 
<dt>get-feature-list Get Feature List</dt> 
 
<dt>enroll Enroll Feature</dt> 
 
<dt>verify Verify Feature</dt> 
 
<dt>capture Capture Feature</dt> 
 
<dt>search Search Feature</dt> 
 
<dt>clean Clean Feature</dt> 
 
<dt>rename Rename Feature</dt> 

</dl> <h2>BuiltinCommands Usage</h2> <h3>get-driver-list</h3>
<p>Usage: biometric-auth-client get-driver-list [-afbsevi]</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-a</dt> 
<dd>Show all fields (Highest priority)</dd> 
<dt>-f FEATURE_NAME</dt> 
<dd>Show 'Driver Full Name' fields</dd> 
<dt>-b</dt> 
<dd>Show 'Biometric Type' fields</dd> 
<dt>-s</dt> 
<dd>Show 'Storge Type' fields</dd> 
<dt>-e</dt> 
<dd>Show 'Feature Type' fields</dd> 
<dt>-v</dt> 
<dd>Show 'Verify Type' fields</dd> 
<dt>-i INDEX</dt> 
<dd>Show 'Identify Type' fields</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client get-driver-list&quot; help message and exit</dd>
</dl> <h3>get-device-list</h3>
<p>Usage: biometric-auth-client get-device-list [-afbsevi]</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-a</dt> 
<dd>Show all fields (Highest priority)</dd> 
<dt>-f FEATURE_NAME</dt> 
<dd>Show 'Driver Full Name' fields</dd> 
<dt>-b</dt> 
<dd>Show 'Biometric Type' fields</dd> 
<dt>-s</dt> 
<dd>Show 'Storge Type' fields</dd> 
<dt>-e</dt> 
<dd>Show 'Feature Type' fields</dd> 
<dt>-v</dt> 
<dd>Show 'Verify Type' fields</dd> 
<dt>-i INDEX</dt> 
<dd>Show 'Identify Type' fields</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client get-device-list&quot; help message and exit</dd>
</dl> <h3>get-feature-list</h3>
<p>Usage: biometric-auth-client get-feature-list [-u USER_NAME] -d DRIVER_ID</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-u USER_NAME</dt> 
<dd>User Name (Default is current user)</dd> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client get-feature-list&quot; help message and exit</dd>
</dl> <h3>enroll</h3>
<p>Usage: biometric-auth-client enroll [-u USER_NAME] -d DRIVER_ID -n FEATURE_NAME</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-u USER_NAME</dt> 
<dd>User Name (Default is current user)</dd> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-f FEATURE_NAME</dt> 
<dd>Feature Name</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client enroll&quot; help message and exit</dd>
</dl> <h3>verify</h3>
<p>Usage: biometric-auth-client verify [-u USER_NAME] -d DRIVER_ID -i INDEX</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-u USER_NAME</dt> 
<dd>User Name (Default is current user)</dd> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-i INDEX</dt> 
<dd>Feature Index</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client verify&quot; help message and exit</dd>
</dl> <h3>capture</h3>
<p>Usage: biometric-auth-client capture -d DRIVER_ID</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client capture&quot; help message and exit</dd>
</dl> <h3>search</h3>
<p>Usage: biometric-auth-client search [-u USER_NAME] -d DRIVER_ID [-s INDEX_START] [-e INDEX_END]</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-u USER_NAME</dt> 
<dd>User Name (Not set to search for all users)</dd> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-s INDEX_START</dt> 
<dd>Start of Feature Index (default 0)</dd> 
<dt>-e INDEX_END</dt> 
<dd>End of Feature Index (default -1, means search all)</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client search&quot; help message and exit</dd>
</dl> <h3>clean</h3>
<p>Usage: biometric-auth-client clean [-u USER_NAME] -d DRIVER_ID -i INDEX</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-u USER_NAME</dt> 
<dd>User Name (Default is current user)</dd> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-i INDEX</dt> 
<dd>The Feature Index You Want To Delete (-1 means delete all)</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client clean&quot; help message and exit</dd>
</dl> <h3>rename</h3>
<p>Usage: biometric-auth-client rename [-u USER_NAME] -d DRIVER_ID -i INDEX -n NEW_NAME</p>
<dl> 
<dt>OPTIONS:</dt> 

</dl> <dl> 
<dt>-u USER_NAME</dt> 
<dd>User Name (Default is current user)</dd> 
<dt>-d DRIVER_ID</dt> 
<dd>Driver(or Device) ID</dd> 
<dt>-i INDEX</dt> 
<dd>The Feature Index that needs to be renamed</dd> 
<dt>-n NEW_NAME</dt> 
<dd>New Feature Name</dd> 
<dt>-h, --help</dt> 
<dd>Display &quot;biometric-auth-client rename&quot; help message and exit</dd>
</dl>
