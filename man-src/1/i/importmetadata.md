---
title: "importMetadata(1)"
name: "importmetadata"
section: "1"
letter: "i"
url: "/docs/linux/man/1-importmetadata/"
description: "importMetadata – Script to import SAML federation metadata into LL::NG configuration"
---

<p>importMetadata – Script to import SAML federation metadata into LL::NG configuration</p> <h2>SYNOPSIS</h2>
<p>importMetadata -m &lt;metadata URL&gt; [options]</p><p>Options:</p><pre><code>    -m, --metadata          URL of metadata document
    -i, --idpconfprefix     Prefix used to set IDP configuration key
    -s, --spconfprefix      Prefix used to set SP configuration key
    --ignore-sp             ignore SP matching this entityID (can be specified multiple times)
    --ignore-idp            ignore IdP matching this entityID (can be specified multiple times)
    -a, --nagios            output statistics in Nagios format
    -r, --remove            remove provider from LemonLDAP::NG if it does not appear in metadata
    -n, --dry-run           print statistics but do not apply changes
    -c, --config-file       use provided configuration file
    -v, --verbose           increase verbosity of output
    -h, --help              print full documentation</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-m </b><b><i>URL</i></b>, <b>--metadata=</b><b><i>URL</i></b><b></b></dt> 
<dd>Specifies the &lt;URL&gt; of the metadata document to import</dd> 
<dt><b>-i </b><b><i>PREFIX</i></b>, <b>--idpconfprefix=</b><b><i>PREFIX</i></b><b></b></dt> 
<dd>Prefix each IDP found the metadata document with the &lt;PREFIX&gt; when registring them into LemonLDAP::NG</dd> 
<dt><b>-s </b><b><i>PREFIX</i></b>, <b>--spconfprefix=</b><b><i>PREFIX</i></b><b></b></dt> 
<dd>Prefix each SP found the metadata document with the &lt;PREFIX&gt; when registring them into LemonLDAP::NG</dd> 
<dt><b>--ignore-sp=</b><b><i>ENTITYID</i></b></dt> 
<dd>Ignore the specified Service Provider &lt;ENTITYID&gt;. It will not be added, updated or deleted from LemonLDAP::NG configuration</dd> 
<dt><b>--ignore-idp=</b><b><i>ENTITYID</i></b></dt> 
<dd>Ignore the specified Identity Provider &lt;ENTITYID&gt;. It will not be added, updated or deleted from LemonLDAP::NG configuration</dd> 
<dt><b>-a</b>, <b>--nagios</b></dt> 
<dd>After each run, print statistics about added/modified/deleted items in Nagios format</dd> 
<dt><b>-r</b>, <b>--remove</b></dt> 
<dd>If this option is used, after a successful import, existing SP/IDPs who match the configuration prefix will be removed from LemonLDAP::NG if they were not present in the imported metadata</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>This option prevents the modified configuration from being saved. It can be used for testing.</dd> 
<dt><b>-c</b>, <b>--config-file</b></dt> 
<dd>Using a configuration file lets you do advanced configuration on a global per-provider basis. The configuration file is stored in .ini format. Here is an example file  <pre>    # main script options, these will be overriden by the CLI options
    [main]
    dry-run=1
    verbose=1
    metadata=http://url/to/metadata.xml
    ; Multi-value options
    ignore-idp=entity-id-to-ignore-1
    ignore-idp=entity-id-to-ignore-2
    # Default exported attributes for IDPs
    [exportedAttributes]
    cn=0;cn
    eduPersonPrincipalName=0;eduPersonPrincipalName
    ...
    # options that apply to all providers
    [ALL]
    ; Disable signature requirement on requests
    samlSPMetaDataOptionsCheckSSOMessageSignature=0
    samlSPMetaDataOptionsCheckSLOMessageSignature=0
    ; Store SAML assertions in session
    samlIDPMetaDataOptionsStoreSAMLToken=1
    ; Mark ePPN as always required
    attribute_required_eduPersonPrincipalName=1
    ...
    # Specific provider configurations
    [https://test-sp.federation.renater.fr]
    ; All attributes are optional for this provider
    attribute_required=0
    ; Override some options
    samlSPMetaDataOptionsNameIDFormat=persistent
    [https://idp.renater.fr/idp/shibboleth]
    ; declare an extra attribute from this provider
    exported_attribute_eduPersonAffiliation=1;uid
    </pre> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Increase verbosity during script execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays the script's documentation</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>Clement Oudot, &lt;clement@oodo.net&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p>
