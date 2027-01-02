---
title: "slapm-ppm(5)"
name: "slapm-ppm"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapm-ppm/"
description: "ppm (Password Policy Module) – extension of the password policy overlay"
---

<p>ppm (Password Policy Module) – extension of the password policy overlay</p> <h2>SYNOPSIS</h2>
<pre><code>ETCDIR/ppm.example</code></pre><h2>DESCRIPTION</h2>
<p><b>ppm</b> is an OpenLDAP module for checking password quality when they are modified. Passwords are checked against the presence or absence of certain character classes.</p>
<p>This module is used as an extension of the OpenLDAP password policy controls, see <a href="/docs/linux/man/5-slapo-ppolicy/">slapo-ppolicy</a>(5) section <b>pwdCheckModule</b>.</p> <h2>USAGE</h2>
<p>Create a password policy entry and indicate the path of the ppm.so library and the content of the desired policy. Use a base64 tool to code / decode the content of the policy stored into <b>pwdCheckModuleArg</b>.</p>
<p>Here is an example for OpenLDAP 2.6:</p>
<dl> 
 
<dd> <pre>dn: cn=default,ou=policies,dc=my-domain,dc=com
objectClass: pwdPolicy
objectClass: top
objectClass: pwdPolicyChecker
objectClass: person
pwdCheckQuality: 2
pwdAttribute: userPassword
sn: default
cn: default
pwdMinLength: 6
pwdCheckModuleArg:: bWluUXVhbGl0eSAzCmNoZWNrUkROIDAKY2hlY2tBdHRyaWJ1dGVzCmZvcmJpZGRlbkNoYXJzCm1heENvbnNlY3V0aXZlUGVyQ2xhc3MgMAp1c2VDcmFja2xpYiAwCmNyYWNrbGliRGljdCAvdmFyL2NhY2hlL2NyYWNrbGliL2NyYWNrbGliX2RpY3QKY2xhc3MtdXBwZXJDYXNlIEFCQ0RFRkdISUpLTE1OT1BRUlNUVVZXWFlaIDAgMSAwCmNsYXNzLWxvd2VyQ2FzZSBhYmNkZWZnaGlqa2xtbm9wcXJzdHV2d3h5eiAwIDEgMApjbGFzcy1kaWdpdCAwMTIzNDU2Nzg5IDAgMSAwCmNsYXNzLXNwZWNpYWwgPD4sPzsuOi8hwqfDuSUqwrVewqgkwqPCsibDqX4iIyd7KFstfMOoYF9cw6dew6BAKV3CsD19KyAwIDEgMAoK
pwdUseCheckModule: TRUE
    </pre> </dd>
</dl>
<p>For OpenLDAP 2.5, you must add a <b>pwdCheckModule</b> attribute pointing to the ppm module (for example /usr/local/lib/ppm.so), and remove the <b>pwdUseCheckModule</b> attribute.</p>
<p>See <b>slapo-ppolicy</b> for more information, but to sum up:</p>
<dl> 
<dt>•</dt> 
<dd>enable ppolicy overlay in your database.</dd> 
<dt>•</dt> 
<dd>define a default password policy in OpenLDAP configuration or use pwdPolicySubentry attribute to point to the given policy.</dd>
</dl>
<p>This example show the activation for a <b>slapd.conf</b> file for OpenLDAP 2.6 (see <b>slapd-config</b> and <b>slapo-ppolicy</b> for more information for <b>cn=config</b> configuration)</p>
<dl> 
 
<dd> <pre>overlay ppolicy
ppolicy_default &quot;cn=default,ou=policies,dc=my-domain,dc=com&quot;
ppolicy_check_module /usr/local/openldap/libexec/openldap/ppm.so
#ppolicy_use_lockout   # for having more infos about the lockout
    </pre> </dd>
</dl>
<p>For OpenLDAP 2.5, you must remove <b>ppolicy_check_module</b> parameter as it is managed in the password policy definition</p> <h2>FEATURES</h2>
<p>Here are the main features:</p>
<dl> 
<dt>•</dt> 
<dd>4 character classes are defined by default: upper case, lower case, digits and special characters.</dd> 
<dt>•</dt> 
<dd>more character classes can be defined, just write your own.</dd> 
<dt>•</dt> 
<dd>passwords must match the amount of quality points. A point is validated when at least m characters of the corresponding character class are present in the password.</dd> 
<dt>•</dt> 
<dd>passwords must have at least n of the corresponding character class present, else they are rejected.</dd> 
<dt>•</dt> 
<dd>passwords must have at the most x occurrences of characters from the corresponding character class, else they are rejected.</dd> 
<dt>•</dt> 
<dd>the three previous criteria are checked against any specific character class defined.</dd> 
<dt>•</dt> 
<dd>if a password contains any of the forbidden characters, then it is rejected.</dd> 
<dt>•</dt> 
<dd>if a password contains tokens from the RDN, then it is rejected.</dd> 
<dt>•</dt> 
<dd>if a password contains tokens from defined attributes, then it is rejected.</dd> 
<dt>•</dt> 
<dd>if a password does not pass cracklib check, then it is rejected.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Since OpenLDAP 2.5 version, ppm configuration is held in a binary attribute of the password policy: <b>pwdCheckModuleArg</b></p>
<p>The example file (<b>/usr/local/etc/openldap/ppm.example</b> by default) is to be considered as an example configuration, to import in the <b>pwdCheckModuleArg</b> attribute. It is also used for testing passwords with the test program provided.</p>
<p>If for some reasons, any parameter is not found, it will be given its default value.</p>
<p>Note: you can still compile ppm to use the configuration file, by enabling <b>PPM_READ_FILE</b> in <b>ppm.h</b> (but this is deprecated now). If you decide to do so, you can use the <b>PPM_CONFIG_FILE</b> environment variable for overloading the configuration file path.</p>
<p>The syntax of a configuration line is:</p>
<dl> 
 
<dd> <pre>parameter value [min] [minForPoint] [max]
    </pre> </dd>
</dl>
<p>with spaces being delimiters and Line Feed (LF) ending the line.</p>
<p>Parameter names <b>are</b> case sensitive.</p>
<p>Lines beginning by a <b>#</b> are considered as comments.</p>
<p>The default configuration is the following:</p>
<dl> 
 
<dd> <pre># minQuality parameter
# Format:
# minQuality [NUMBER]
# Description:
# One point is granted for each class for which MIN_FOR_POINT criteria is fulfilled.
# defines the minimum point numbers for the password to be accepted.
minQuality 3
# checkRDN parameter
# Format:
# checkRDN [0 | 1]
# Description:
# If set to 1, password must not contain a token from the RDN.
# Tokens are separated by the following delimiters : space tabulation _ - , ; £
checkRDN 0
# checkAttributes parameter
# Format:
# checkAttributes [ATTR1,ATTR2,...]
# Description:
# Password must not contain a token from the values in the given list of attributes
# Tokens are substrings of the values of the given attributes,
# delimited by: space tabulation _ - , ; @
# For example, if uid=&quot;the wonderful entry&quot;,
# password must not contain &quot;the&quot;, nor &quot;wonderful&quot;, nor &quot;entry&quot;
checkAttributes
# forbiddenChars parameter
# Format:
# forbiddenChars [CHARACTERS_FORBIDDEN]
# Description:
# Defines the forbidden characters list (no separator).
# If one of them is found in the password, then it is rejected.
forbiddenChars
# maxConsecutivePerClass parameter
# Format:
# maxConsecutivePerClass [NUMBER]
# Description:
# Defines the maximum number of consecutive character allowed for any class
maxConsecutivePerClass 0
# useCracklib parameter
# Format:
# useCracklib [0 | 1]
# Description:
# If set to 1, the password must pass the cracklib check
useCracklib 0
# cracklibDict parameter
# Format:
# cracklibDict [path_to_cracklib_dictionary]
# Description:
# directory+filename-prefix that your version of CrackLib will go hunting for
# For example, /var/pw_dict resolves as /var/pw_dict.pwd,
# /var/pw_dict.pwi and /var/pw_dict.hwm dictionary files
cracklibDict /var/cache/cracklib/cracklib_dict
# classes parameter
# Format:
# class-[CLASS_NAME] [CHARACTERS_DEFINING_CLASS] [MIN] [MIN_FOR_POINT] [MAX]
# Description:
# [CHARACTERS_DEFINING_CLASS]: characters defining the class (no separator)
# [MIN]: If at least [MIN] characters of this class is not found in the password, then it is rejected
# [MIN_FOR_POINT]: one point is granted if password contains at least [MIN_FOR_POINT] character numbers of this class
# [MAX]: if &gt; [MAX] occurrences of characters from this class are found, then the password is rejected (0 means no maximum)
class-upperCase ABCDEFGHIJKLMNOPQRSTUVWXYZ 0 1 0
class-lowerCase abcdefghijklmnopqrstuvwxyz 0 1 0
class-digit 0123456789 0 1 0
class-special &lt;&gt;,?;.:/!§ù%*µ^¨$£²&amp;é~&quot;#'{([-|è`_\ç^à@)]°=}+ 0 1 0
    </pre> </dd>
</dl> <h2>EXAMPLE</h2>
<p>With this policy:</p>
<dl> 
 
<dd> <pre>minQuality 4
forbiddenChars .?,
checkRDN 1
checkAttributes mail
class-upperCase ABCDEFGHIJKLMNOPQRSTUVWXYZ 0 5 0
class-lowerCase abcdefghijklmnopqrstuvwxyz 0 12 0
class-digit 0123456789 0 1 0
class-special &lt;&gt;,?;.:/!§ù%*µ^¨$£²&amp;é~&quot;#'{([-|è`_\ç^à@)]°=}+ 0 1 0
class-myClass :) 1 1 0
    </pre> </dd>
</dl>
<p>the password <b>ThereIsNoCowLevel)</b> is working, because:</p>
<dl> 
<dt>•</dt> 
<dd>it has 4 character classes validated : upper, lower, special, and myClass</dd> 
<dt>•</dt> 
<dd>it has no character among .?,</dd> 
<dt>•</dt> 
<dd>it has at least one character among : or )</dd>
</dl>
<p>but it won’t work for the user uid=John Cowlevel,ou=people,cn=example,cn=com, because the token “Cowlevel” from his RDN exists in the password (case insensitive).</p>
<p>Also, it won’t work for a mail attribute containing: “thereis@domain.com” because the part “thereis” matches the password.</p> <h2>LOGS</h2>
<p>If a user password is rejected by <b>ppm</b>, the user will get this type of message:</p>
<p>Typical user message from ldappasswd(5):</p>
<dl> 
 
<dd> <pre>  Result: Constraint violation (19)
  Additional info: Password for dn=\&quot;%s\&quot; does not pass required number of strength checks (2 of 3)
    </pre> </dd>
</dl>
<p>A more detailed message is written to the server log.</p>
<p>While evaluating a password change, you should observe something looking at this in the logs:</p>
<dl> 
 
<dd> <pre>ppm: entry uid=jack.oneill,ou=people,dc=my-domain,dc=com
ppm: Reading pwdCheckModuleArg attribute
ppm: RAW configuration: minQuality 3#012checkRDN 0#012checkAttributes mail,uid#012forbiddenChars#012maxConsecutivePerClass 0#012useCracklib 0#012cracklibDict /var/cache/cracklib/cracklib_dict#012class-upperCase ABCDEFGHIJKLMNOPQRSTUVWXYZ 0 1 0#012class-lowerCase abcdefghijklmnopqrstuvwxyz 0 1 0#012class-digit 0123456789 0 1 0#012class-special &lt;&gt;,?;.:/!§ù%*µ^¨$£²&amp;é~&quot;#'{([-|è`_\ç^à@)]°=}+ 0 1 0
ppm: Parsing pwdCheckModuleArg attribute
ppm: get line: minQuality 3
ppm: Param = minQuality, value = 3, min = (null), minForPoint= (null)
ppm:  Accepted replaced value: 3
ppm: get line: checkRDN 0
ppm: Param = checkRDN, value = 0, min = (null), minForPoint= (null)
ppm:  Accepted replaced value: 0
ppm: get line: checkAttributes mail,uid
ppm: Param = checkAttributes, value = mail,uid, min = (null), minForPoint= (null)
ppm:  Accepted replaced value: mail,uid
ppm: get line: forbiddenChars
ppm: No value, goto next parameter
ppm: get line: maxConsecutivePerClass 0
ppm: Param = maxConsecutivePerClass, value = 0, min = (null), minForPoint= (null)
ppm:  Accepted replaced value: 0
ppm: get line: useCracklib 0
ppm: Param = useCracklib, value = 0, min = (null), minForPoint= (null)
ppm:  Accepted replaced value: 0
ppm: get line: cracklibDict /var/cache/cracklib/cracklib_dict
ppm: Param = cracklibDict, value = /var/cache/cracklib/cracklib_dict, min = (null), minForPoint= (null)
ppm:  Accepted replaced value: /var/cache/cracklib/cracklib_dict
ppm: get line: class-upperCase ABCDEFGHIJKLMNOPQRSTUVWXYZ 0 1 0
ppm: Param = class-upperCase, value = ABCDEFGHIJKLMNOPQRSTUVWXYZ, min = 0, minForPoint = 1, max = 0
ppm:  Accepted replaced value: ABCDEFGHIJKLMNOPQRSTUVWXYZ
ppm: get line: class-lowerCase abcdefghijklmnopqrstuvwxyz 0 1 0
ppm: Param = class-lowerCase, value = abcdefghijklmnopqrstuvwxyz, min = 0, minForPoint = 1, max = 0
ppm:  Accepted replaced value: abcdefghijklmnopqrstuvwxyz
ppm: get line: class-digit 0123456789 0 1 0
ppm: Param = class-digit, value = 0123456789, min = 0, minForPoint = 1, max = 0
ppm:  Accepted replaced value: 0123456789
ppm: get line: class-special &lt;&gt;,?;.:/!§ù%*µ^¨$£²&amp;é~&quot;#'{([-|è`_\ç^à@)]°=}+ 0 1 0
ppm: Param = class-special, value = &lt;&gt;,?;.:/!§ù%*µ^¨$£²&amp;é~&quot;#'{([-|è`_\ç^à@)]°=}+, min = 0, minForPoint = 1, max = 0
ppm:  Accepted replaced value: &lt;&gt;,?;.:/!§ù%*µ^¨$£²&amp;é~&quot;#'{([-|è`_\ç^à@)]°=}+
ppm: 1 point granted for class class-upperCase
ppm: 1 point granted for class class-lowerCase
ppm: Reallocating szErrStr from 64 to 179
check_password_quality: module error: (/usr/local/openldap/libexec/openldap/ppm.so) Password for dn=&quot;uid=jack.oneill,ou=people,dc=my-domain,dc=com&quot; does not pass required number of strength checks (2 of 3).[1]
    </pre> </dd>
</dl> <h2>TESTS</h2>
<p>There is a unit test script: <b>unit_tests.sh</b> that illustrates checking some passwords.</p>
<p>It is possible to test one particular password using directly the test program:</p>
<dl> 
 
<dd> <pre>cd /usr/local/lib
LD_LIBRARY_PATH=. ./ppm_test &quot;uid=test,ou=users,dc=my-domain,dc=com&quot; &quot;my_password&quot; &quot;/usr/local/etc/openldap/ppm.example&quot; &amp;&amp; echo OK
    </pre> </dd>
</dl> <h2>FILES</h2>
<p><b>/usr/local/etc/openldap/ppm.example</b></p> <p>example of ppm configuration to be inserted in <b>pwdCheckModuleArg</b> attribute of given password policy</p> <p><b>ppm.so</b></p> <p>ppm library, loaded by the <b>pwdCheckModule</b> attribute of given password policy (OpenLDAP 2.5) or by the <b>ppolicy_check_module</b> / <b>olcPPolicyCheckModule</b> parameters of the ppolicy overlay (OpenLDAP 2.6)</p> <p><b>ppm_test</b></p> <p>small test program for checking password in a command-line</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapo-ppolicy/">slapo-ppolicy</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was developed in 2014-2022 by David Coutadeur.</p>
