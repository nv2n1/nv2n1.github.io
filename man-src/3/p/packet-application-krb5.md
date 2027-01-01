---
title: "packet.application.krb5(3)"
name: "packet-application-krb5"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-application-krb5/"
description: "packet.application.krb5 – KRB5 module"
---

<p>packet.application.krb5 – KRB5 module</p> <h2>DESCRIPTION</h2>
<p>Decode KRB5 layer Decoding using ASN.1 DER (Distinguished Encoding Representation)</p>
<p>RFC 4120 The Kerberos Network Authentication Service (V5) RFC 6113 A Generalized Framework for Kerberos Pre-Authentication</p> <h2>CLASSES</h2> <h3>class APOptions(packet.utils.OptionFlags)</h3>
<pre>AP Option flags
</pre> <h3>class AP_REP(baseobj.BaseObj)</h3>
<pre>AP-REP  ::= [APPLICATION 15] SEQUENCE {
    pvno      [0] INTEGER (5),
    msg-type  [1] INTEGER (15),
    enc-part  [2] EncryptedData -- EncAPRepPart
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class AP_REQ(baseobj.BaseObj)</h3>
<pre>AP-REQ  ::= [APPLICATION 14] SEQUENCE {
    pvno           [0] INTEGER (5),
    msg-type       [1] INTEGER (14),
    options        [2] APOptions,
    ticket         [3] Ticket,
    authenticator  [4] EncryptedData -- Authenticator
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class Checksum(baseobj.BaseObj)</h3>
<pre>Checksum  ::= SEQUENCE {
    cksumtype  [0] Int32,
    checksum   [1] OCTET STRING
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class EncryptedData(baseobj.BaseObj)</h3>
<pre>EncryptedData  ::= SEQUENCE {
    etype   [0] Int32 -- EncryptionType --,
    kvno    [1] UInt32 OPTIONAL,
    cipher  [2] OCTET STRING -- ciphertext
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class EtypeInfo2Entry(baseobj.BaseObj)</h3>
<pre>ETYPE-INFO2-ENTRY  ::= SEQUENCE {
    etype      [0] Int32,
    salt       [1] KerberosString OPTIONAL,
    s2kparams  [2] OCTET STRING OPTIONAL
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class HostAddress(baseobj.BaseObj)</h3>
<pre>HostAddress  ::= SEQUENCE  {
    addr-type  [0] Int32,
    address    [1] OCTET STRING
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KDCOptions(packet.utils.OptionFlags)</h3>
<pre>KDC Option flags
</pre> <h3>class KDC_REP(baseobj.BaseObj)</h3>
<pre>KDC-REP  ::= SEQUENCE {
    pvno      [0] INTEGER (5),
    msg-type  [1] INTEGER (11 -- AS -- | 13 -- TGS --),
    padata    [2] SEQUENCE OF PA-DATA OPTIONAL
                  -- NOTE: not empty --,
    crealm    [3] Realm,
    cname     [4] PrincipalName,
    ticket    [5] Ticket,
    enc-part  [6] EncryptedData
                  -- EncASRepPart or EncTGSRepPart,
                  -- as appropriate
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KDC_REQ(baseobj.BaseObj)</h3>
<pre>KDC-REQ  ::= SEQUENCE {
    -- NOTE: first tag is [1], not [0]
    pvno      [1] INTEGER (5) ,
    msg-type  [2] INTEGER (10 -- AS -- | 12 -- TGS --),
    padata    [3] SEQUENCE OF PA-DATA OPTIONAL
                  -- NOTE: not empty --,
    req-body  [4] KDC-REQ-BODY
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KDC_REQ_BODY(baseobj.BaseObj)</h3>
<pre>KDC-REQ-BODY  ::= SEQUENCE {
    options                  [0] KDCOptions,
    cname                    [1] PrincipalName OPTIONAL
                                 -- Used only in AS-REQ --,
    realm                    [2] Realm
                                 -- Server's realm
                                 -- Also client's in AS-REQ --,
    sname                    [3] PrincipalName OPTIONAL,
    from                     [4] KerberosTime OPTIONAL,
    till                     [5] KerberosTime,
    rtime                    [6] KerberosTime OPTIONAL,
    nonce                    [7] UInt32,
    etype                    [8] SEQUENCE OF Int32 -- EncryptionType
                                 -- in preference order --,
    addresses                [9] HostAddresses OPTIONAL,
    enc-authorization-data  [10] EncryptedData OPTIONAL
                                 -- AuthorizationData --,
    additional-tickets      [11] SEQUENCE OF Ticket OPTIONAL
                                 -- NOTE: not empty
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KRB5(baseobj.BaseObj)</h3>
<pre>KRB5 object
Usage:
    from packet.application.krb5 import KRB5
    # Decode KRB5 layer
    x = KRB5(pktt, proto)
Object definition:
KRB5(
    appid = int,  # Application Identifier
    kdata = KDC_REQ|KDC_REP|KRB_ERROR
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__bool__(self)</b>
Truth value testing for the built-in operation bool()</pre>
<pre><b>__init__(self, pktt, proto)</b>
Constructor
Initialize object's private data.
</pre> <dl> 
<dt><b>pktt:</b></dt> 
<dd> <pre>Packet trace object (packet.pktt.Pktt) so this layer has
access to the parent layers.</pre> </dd> 
<dt><b>proto:</b></dt> 
<dd> <pre>Transport layer protocol.</pre> </dd>
</dl>  <h3>class KRB_ERROR(baseobj.BaseObj)</h3>
<pre>KRB-ERROR  ::= [APPLICATION 30] SEQUENCE {
    pvno        [0] INTEGER (5),
    msg-type    [1] INTEGER (30),
    ctime       [2] KerberosTime OPTIONAL,
    cusec       [3] Microseconds OPTIONAL,
    stime       [4] KerberosTime,
    susec       [5] Microseconds,
    error-code  [6] Int32,
    crealm      [7] Realm OPTIONAL,
    cname       [8] PrincipalName OPTIONAL,
    realm       [9] Realm -- service realm --,
    sname       [10] PrincipalName -- service name --,
    e-text      [11] KerberosString OPTIONAL,
    e-data      [12] OCTET STRING OPTIONAL
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KrbFastArmor(baseobj.BaseObj)</h3>
<pre>KrbFastArmor  ::= SEQUENCE {
    armor-type   [0] Int32,
        -- Type of the armor.
    armor-value  [1] OCTET STRING,
        -- Value of the armor.
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KrbFastArmoredRep(baseobj.BaseObj)</h3>
<pre>KrbFastArmoredRep ::= SEQUENCE {
   enc-fast-rep  [0] EncryptedData, -- KrbFastResponse --
       -- The encryption key is the armor key in the request, and
       -- the key usage number is KEY_USAGE_FAST_REP.
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class KrbFastArmoredReq(baseobj.BaseObj)</h3>
<pre>KrbFastArmoredReq ::= SEQUENCE {
    armor        [0] KrbFastArmor OPTIONAL,
        -- Contains the armor that identifies the armor key.
        -- MUST be present in AS-REQ.
    req-checksum [1] Checksum,
        -- For AS, contains the checksum performed over the type
        -- KDC-REQ-BODY for the req-body field of the KDC-REQ
        -- structure;
        -- For TGS, contains the checksum performed over the type
        -- AP-REQ in the PA-TGS-REQ padata.
        -- The checksum key is the armor key, the checksum
        -- type is the required checksum type for the enctype of
        -- the armor key, and the key usage number is
        -- KEY_USAGE_FAST_REQ_CHKSUM.
    enc-fast-req [2] EncryptedData, -- KrbFastReq --
        -- The encryption key is the armor key, and the key usage
        -- number is KEY_USAGE_FAST_ENC.
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class PrincipalName(baseobj.BaseObj)</h3>
<pre>PrincipalName  ::= SEQUENCE {
    name-type    [0] Int32,
    name-string  [1] SEQUENCE OF KerberosString
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class Ticket(baseobj.BaseObj)</h3>
<pre>Ticket  ::= [APPLICATION 1] SEQUENCE {
    tkt-vno   [0] INTEGER (5),
    realm     [1] Realm,
    sname     [2] PrincipalName,
    enc-part  [3] EncryptedData -- EncTicketPart
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h3>class krb5_addrtype(packet.utils.Enum)</h3>
<pre>enum krb5_addrtype
</pre> <h3>class krb5_adtype(packet.utils.Enum)</h3>
<pre>enum krb5_adtype
</pre> <h3>class krb5_application(packet.utils.Enum)</h3>
<pre>enum krb5_application
</pre> <h3>class krb5_ctype(packet.utils.Enum)</h3>
<pre>enum krb5_ctype
</pre> <h3>class krb5_etype(packet.utils.Enum)</h3>
<pre>enum krb5_etype
</pre> <h3>class krb5_fatype(packet.utils.Enum)</h3>
<pre>enum krb5_fatype
</pre> <h3>class krb5_patype(packet.utils.Enum)</h3>
<pre>enum krb5_patype
</pre> <h3>class krb5_principal(packet.utils.Enum)</h3>
<pre>enum krb5_principal
</pre> <h3>class krb5_status(packet.utils.Enum)</h3>
<pre>enum krb5_status
</pre> <h3>class paData(baseobj.BaseObj)</h3>
<pre>PA-DATA  ::= SEQUENCE {
    -- NOTE: first tag is [1], not [0]
    padata-type   [1] Int32,
    padata-value  [2] OCTET STRING
}
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, obj)</b>
Constructor
Initialize object's private data according to the arguments given.
Arguments can be given as positional, named arguments or a
combination of both.</pre> <h2>FUNCTIONS</h2>
<pre><b>KerberosTime(stime, usec=None)</b>
Convert floating point time to a DateStr object,
include the microseconds if given</pre>
<pre><b>Optional(obj, objtype)</b>
Get Optional item of the given object type</pre>
<pre><b>SequenceOf(obj, objtype)</b>
SEQUENCE OF: return list of the given object type</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.application.krb5_const(3),</b> <b>packet.derunpack(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
