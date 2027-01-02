---
title: "Lemonldap::NG::Portal::Lib::2fDevices(3)"
name: "lemonldap-ng-portal-lib-2fdevices"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-portal-lib-2fdevices/"
description: "Lemonldap::NG::Portal::Lib::2fDevices – Role for registrable second factors"
---

<p>Lemonldap::NG::Portal::Lib::2fDevices – Role for registrable second factors</p> <h2>DESCRIPTION</h2>
<p>This role provides LemonLDAP::NG modules with a high-level interface to storing information on registrable second factors into the persistent session.</p>
<p>It is recommended that _2fDevices is never accessed directly from code outside of this module</p> <h2>METHODS</h2>
<dl> 
<dt>update2fDevice</dt> 
<dd>Updates one field of a registered device  <pre>    $self-&gt;update2fDevice($req, $info, $type, $key, $value, $update_key, $update_value);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 
 
<dt>type: 'type' field of the device to update</dt> 
 
<dt>key, value: update the device whose 'key' field equals value</dt> 
 
<dt>update_key, update_value: set the matched devices' 'update_key' field to update_value</dt> 

</dl> <p>Returns true if the update was sucessful</p> <dl> 
<dt>add2fDevice</dt> 
<dd>Store a new device  <pre>    $self-&gt;add2fDevice($req, $info, $device);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 
 
<dt>device: hashref of device details. It must contain at least a 'type', 'name' and 'epoch' key</dt> 

</dl> <p>Returns true if the update was sucessful</p> <dl> 
<dt>del2fDevices</dt> 
<dd>Delete the devices specified in the @$devices array  <pre>    $self-&gt;del2fDevices($req, $info, $devices);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 
 
<dt>device: arrayref of type+epoch hashrefs</dt> 
<dd> <pre>    [ { type =&gt; xxx, epoch =&gt; xxx }, { type =&gt; xxx, epoch =&gt; xxx } ]
    </pre> </dd>
</dl> <p>Returns true if the update was sucessful</p> <dl> 
<dt>del2fDevice</dt> 
<dd>Delete a single device  <pre>    $self-&gt;del2fDevice($req, $info, $type, $epoch);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 
 
<dt>type: type of the device to remove</dt> 
 
<dt>epoch: timestamp of the device to remove</dt> 

</dl> <p>Returns true if the update was sucessful</p> <dl> 
<dt>find2fDevicesByKey</dt> 
<dd>Find devices from one of its attributes  <pre>    $self-&gt;find2fDevicesByKey($req, $info, $type, $key, $value);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 
 
<dt>type: device type</dt> 
 
<dt>key, value: attribute to search in the device hash and the value to filter on</dt> 

</dl> <p>Returns an array of devices for which type, key and value match the supplied ones</p> <dl> 
<dt>get2fDevices</dt> 
<dd>Return all registrable devices.  <pre>    $self-&gt;get2fDevices($req, $info);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 

</dl> <p>Returns an arrayref of all registrable devices, or undef if an error occured</p> <dl> 
<dt>find2fDevicesByType</dt> 
<dd>Return all registrable devices of a certain type. If type is not given, return all registrable devices  <pre>    $self-&gt;find2fDevicesByType($req, $info, $type);
    </pre> </dd>
</dl> <dl> 
<dt>req: Current LemonLDAP::NG request</dt> 
 
<dt>info: hashref of current session information</dt> 
 
<dt>type: type of registrable device to return</dt> 

</dl> <p>Returns an array of all matching devices</p>
