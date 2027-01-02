---
title: "VM::EC2::Security::Token(3)"
name: "vm-ec2-security-token"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-security-token/"
description: "VM::EC2::Security::Token – Temporary security token object"
---

<p>VM::EC2::Security::Token – Temporary security token object</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 use VM::EC2::Security::Policy
 # under your account
 $ec2 = VM::EC2-&gt;new(...);  # as usual
 my $policy = VM::EC2::Security::Policy-&gt;new;
 $policy-&gt;allow('DescribeImages','RunInstances');
 my $token = $ec2-&gt;get_federation_token(-name     =&gt; 'TemporaryUser',
                                        -duration =&gt; 60*60*3, # 3 hrs, as seconds
                                        -policy   =&gt; $policy);
 print $token-&gt;sessionToken,"\n";
 print $token-&gt;accessKeyId,"\n";
 print $token-&gt;secretAccessKey,"\n";
 print $token-&gt;federatedUser,"\n";
 my $serialized = $token-&gt;credentials-&gt;serialize;
 # get the serialized token to the temporary user
 send_data_to_user_somehow($serialized); 
 # under the temporary user's account
 my $serialized = get_data_somehow();
 # create a copy of the token from its serialized form
 my $token = VM::EC2::Security::Credentials-&gt;new_from_serialized($serialized);
 # open a new EC2 connection with this token. User will be
 # able to run all the methods specified in the policy.
 my $ec2   = VM::EC2-&gt;new(-security_token =&gt; $token);
 print $ec2-&gt;describe_images(-owner=&gt;'self');
 # convenience routine; will return a VM::EC2 object authorized
 # to use the current token
 my $ec2   = $token-&gt;new_ec2;
 print $ec2-&gt;describe_images(-owner=&gt;'self');</code></pre><h2>DESCRIPTION</h2>
<p>VM::EC2::Security::Token objects allow you to grant a user access to some or all of your EC2 resources for a limited period of time. The user does not have to have his own AWS account.</p>
<p>Token objects are returned by calls to VM::EC2-&gt;<b>get_federation_token()</b> and <b>get_session_token()</b>. The former call is used to create a temporary user with privileges restricted to those listed in the accompanying policy (a VM::EC2::Security::Policy object). The latter call is used in conjunction with multi-factor authentication devices, such as smart cards. The tokens returned by <b>get_session_token()</b> are not associated with a user account nor a policy, and grant privileges to all EC2 actions and resources. Both federation and session tokens have an expiry time between a few seconds and 36 hours.</p>
<p>A VM::EC2::Security::Credentials object contained within the token contains the temporary secret access key, access key ID, and a session token string that unlocks the access key. The credentials object can be serialized into a form suitable for sending to a user via a secure channel, such as SSL or S/MIME e-mail, and unserialized at the receiving end into a copy of the original credentials object.</p>
<p>Either the token object, or its contained credentials object can be used passed to VM::EC2-&gt;<b>new()</b> via the <b>-security_token</b> parameter in order to gain access to EC2 resources.</p> <h2>METHODS</h2>
<pre> credentials()     -- The VM::EC2::Security::Credentials object
                        that contains the session token, access key ID,
                        and secret key.
 federatedUser()  -- the VM::EC2::Security::FederatedUser object that
                        contains information about the temporary user
                        account.
 packedPolicySize() -- A percentage value indicating the size of the policy in
                         packed form relative to the maximum allowed size. 
                         Policies in excess of 100% will be rejected by the
                         service.
 secret_access_key()-- Convenience method that calls the credentials object's
                        secret_access_key() method.
 access_key_id() --    Convenience method that calls the credentials object's
                        access_key_id() method.
 session_token() --    Convenience method that calls the credentials object's
                        session_token() method.
 new_ec2(@args)  --    Convenience method that returns a VM::EC2 object authorized
                        with the current token. You may pass any of the arguments
                        accepted by VM::EC2-&gt;new(), except that -access_key and 
                        -secret_key will be ignored if present.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate as the session token, and can be used for the -security_token parameter in VM::EC2-&gt;<b>new()</b>.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Security::Credentials VM::EC2::Security::FederatedUser</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
