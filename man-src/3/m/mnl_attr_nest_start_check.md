---
title: "mnl_attr_nest_start_check(3)"
name: "mnl_attr_nest_start_check"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mnl_attr_nest_start_check/"
description: "attr – Netlink attribute helpers"
---

<p>attr – Netlink attribute helpers</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>uint16_t mnl_attr_get_type (const struct nlattr *attr)
uint16_t mnl_attr_get_len (const struct nlattr *attr)
uint16_t mnl_attr_get_payload_len (const struct nlattr *attr)
void * mnl_attr_get_payload (const struct nlattr *attr)
bool mnl_attr_ok (const struct nlattr *attr, int len)
struct nlattr * mnl_attr_next (const struct nlattr *attr)
int mnl_attr_type_valid (const struct nlattr *attr, uint16_t max)
int mnl_attr_validate (const struct nlattr *attr, enum mnl_attr_data_type type)
int mnl_attr_validate2 (const struct nlattr *attr, enum mnl_attr_data_type type, size_t exp_len)
int mnl_attr_parse (const struct nlmsghdr *nlh, unsigned int offset, mnl_attr_cb_t cb, void *data)
int mnl_attr_parse_nested (const struct nlattr *nested, mnl_attr_cb_t cb, void *data)
int mnl_attr_parse_payload (const void *payload, size_t payload_len, mnl_attr_cb_t cb, void *data)
uint8_t mnl_attr_get_u8 (const struct nlattr *attr)
uint16_t mnl_attr_get_u16 (const struct nlattr *attr)
uint32_t mnl_attr_get_u32 (const struct nlattr *attr)
uint64_t mnl_attr_get_u64 (const struct nlattr *attr)
const char * mnl_attr_get_str (const struct nlattr *attr)
void mnl_attr_put (struct nlmsghdr *nlh, uint16_t type, size_t len, const void *data)
void mnl_attr_put_u8 (struct nlmsghdr *nlh, uint16_t type, uint8_t data)
void mnl_attr_put_u16 (struct nlmsghdr *nlh, uint16_t type, uint16_t data)
void mnl_attr_put_u32 (struct nlmsghdr *nlh, uint16_t type, uint32_t data)
void mnl_attr_put_u64 (struct nlmsghdr *nlh, uint16_t type, uint64_t data)
void mnl_attr_put_str (struct nlmsghdr *nlh, uint16_t type, const char *data)
void mnl_attr_put_strz (struct nlmsghdr *nlh, uint16_t type, const char *data)
struct nlattr * mnl_attr_nest_start (struct nlmsghdr *nlh, uint16_t type)
bool mnl_attr_put_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, size_t len, const void *data)
bool mnl_attr_put_u8_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, uint8_t data)
bool mnl_attr_put_u16_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, uint16_t data)
bool mnl_attr_put_u32_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, uint32_t data)
bool mnl_attr_put_u64_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, uint64_t data)
bool mnl_attr_put_str_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, const char *data)
bool mnl_attr_put_strz_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type, const char *data)
struct nlattr * mnl_attr_nest_start_check (struct nlmsghdr *nlh, size_t buflen, uint16_t type)
void mnl_attr_nest_end (struct nlmsghdr *nlh, struct nlattr *start)
void mnl_attr_nest_cancel (struct nlmsghdr *nlh, struct nlattr *start)</code></pre><h2>Detailed Description</h2>
<p>Netlink Type-Length-Value (TLV) attribute:</p>

<pre>        |&lt;-- 2 bytes --&gt;|&lt;-- 2 bytes --&gt;|&lt;-- variable --&gt;|
        -------------------------------------------------
        |     length    |      type     |      value     |
        -------------------------------------------------
        |&lt;--------- header ------------&gt;|&lt;-- payload ---&gt;|
</pre>
<p> <br/> The payload of the Netlink message contains sequences of attributes that are expressed in TLV format.</p> <h2>Function Documentation</h2> <h3>uint16_t mnl_attr_get_len (const struct nlattr * attr)</h3>
<p>mnl_attr_get_len - get length of netlink attribute</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the attribute length that is the attribute header plus the attribute payload.</p>
<p>Definition at line <b>50</b> of file <b>attr.c</b>.</p> <h3>void * mnl_attr_get_payload (const struct nlattr * attr)</h3>
<p>mnl_attr_get_payload - get pointer to the attribute payload</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function return a pointer to the attribute payload.</p>
<p>Definition at line <b>72</b> of file <b>attr.c</b>.</p> <h3>uint16_t mnl_attr_get_payload_len (const struct nlattr * attr)</h3>
<p>mnl_attr_get_payload_len - get the attribute payload-value length</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the attribute payload-value length.</p>
<p>Definition at line <b>61</b> of file <b>attr.c</b>.</p> <h3>const char * mnl_attr_get_str (const struct nlattr * attr)</h3>
<p>mnl_attr_get_str - returns pointer to string attribute.</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the payload of string attribute value.</p>
<p>Definition at line <b>380</b> of file <b>attr.c</b>.</p> <h3>uint16_t mnl_attr_get_type (const struct nlattr * attr)</h3>
<p>mnl_attr_get_type - get type of netlink attribute</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the attribute type.</p>
<p>Definition at line <b>38</b> of file <b>attr.c</b>.</p> <h3>uint16_t mnl_attr_get_u16 (const struct nlattr * attr)</h3>
<p>mnl_attr_get_u16 - returns 16-bit unsigned integer attribute payload</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the 16-bit value of the attribute payload.</p>
<p>Definition at line <b>343</b> of file <b>attr.c</b>.</p> <h3>uint32_t mnl_attr_get_u32 (const struct nlattr * attr)</h3>
<p>mnl_attr_get_u32 - returns 32-bit unsigned integer attribute payload</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the 32-bit value of the attribute payload.</p>
<p>Definition at line <b>354</b> of file <b>attr.c</b>.</p> <h3>uint64_t mnl_attr_get_u64 (const struct nlattr * attr)</h3>
<p>mnl_attr_get_u64 - returns 64-bit unsigned integer attribute.</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the 64-bit value of the attribute payload. This function is align-safe, since accessing 64-bit Netlink attributes is a common source of alignment issues.</p>
<p>Definition at line <b>367</b> of file <b>attr.c</b>.</p> <h3>uint8_t mnl_attr_get_u8 (const struct nlattr * attr)</h3>
<p>mnl_attr_get_u8 - returns 8-bit unsigned integer attribute payload</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute</p>
<p>This function returns the 8-bit value of the attribute payload.</p>
<p>Definition at line <b>332</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_nest_cancel (struct nlmsghdr * nlh, struct nlattr * start)</h3>
<p>mnl_attr_nest_cancel - cancel an attribute nest</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>start</i> pointer to the attribute nest returned by <b>mnl_attr_nest_start()</b></p>
<p>This function updates the attribute header that identifies the nest.</p>
<p>Definition at line <b>714</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_nest_end (struct nlmsghdr * nlh, struct nlattr * start)</h3>
<p>mnl_attr_nest_end - end an attribute nest</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>start</i> pointer to the attribute nest returned by <b>mnl_attr_nest_start()</b></p>
<p>This function updates the attribute header that identifies the nest.</p>
<p>Definition at line <b>701</b> of file <b>attr.c</b>.</p> <h3>struct nlattr * mnl_attr_nest_start (struct nlmsghdr * nlh, uint16_t type)</h3>
<p>mnl_attr_nest_start - start an attribute nest</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type</p>
<p>This function adds the attribute header that identifies the beginning of an attribute nest. This function always returns a valid pointer to the beginning of the nest.</p>
<p>Definition at line <b>514</b> of file <b>attr.c</b>.</p> <h3>struct nlattr * mnl_attr_nest_start_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type)</h3>
<p>mnl_attr_nest_start_check - start an attribute nest</p>
<p><b>Parameters</b></p>
<p><i>buflen</i> size of buffer which stores the message
<br/>
<i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type</p>
<p>This function adds the attribute header that identifies the beginning of an attribute nest. If the nested attribute cannot be added then NULL, otherwise valid pointer to the beginning of the nest is returned.</p>
<p>Definition at line <b>685</b> of file <b>attr.c</b>.</p> <h3>struct nlattr * mnl_attr_next (const struct nlattr * attr)</h3>
<p>mnl_attr_next - get the next attribute in the payload of a netlink message</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to the current attribute</p>
<p>This function returns a pointer to the next attribute after the one passed as parameter. You have to use <b>mnl_attr_ok()</b> to ensure that the next attribute is valid.</p>
<p>Definition at line <b>108</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_ok (const struct nlattr * attr, int len)</h3>
<p>mnl_attr_ok - check if there is room for an attribute in a buffer</p>
<p><b>Parameters</b></p>
<p><i>attr</i> attribute that we want to check if there is room for
<br/>
<i>len</i> remaining bytes in a buffer that contains the attribute</p>
<p>This function is used to check that a buffer, which is supposed to contain an attribute, has enough room for the attribute that it stores, i.e. this function can be used to verify that an attribute is neither malformed nor truncated.</p>

<p>This function does not set errno in case of error since it is intended for iterations. Thus, it returns true on success and false on error.</p>

<p>The len parameter may be negative in the case of malformed messages during attribute iteration, that is why we use a signed integer.</p>
<p>Definition at line <b>93</b> of file <b>attr.c</b>.</p> <h3>int mnl_attr_parse (const struct nlmsghdr * nlh, unsigned int offset, mnl_attr_cb_t cb, void * data)</h3>
<p>mnl_attr_parse - parse attributes</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to netlink message
<br/>
<i>offset</i> offset to start parsing from (if payload is after any header)
<br/>
<i>cb</i> callback function that is called for each attribute
<br/>
<i>data</i> pointer to data that is passed to the callback function</p>
<p>This function allows you to iterate over the sequence of attributes that compose the Netlink message. You can then put the attribute in an array as it usually happens at this stage or you can use any other data structure (such as lists or trees).</p>

<p>This function propagates the return value of the callback, which can be MNL_CB_ERROR, MNL_CB_OK or MNL_CB_STOP.</p>
<p>Definition at line <b>255</b> of file <b>attr.c</b>.</p> <h3>int mnl_attr_parse_nested (const struct nlattr * nested, mnl_attr_cb_t cb, void * data)</h3>
<p>mnl_attr_parse_nested - parse attributes inside a nest</p>
<p><b>Parameters</b></p>
<p><i>nested</i> pointer to netlink attribute that contains a nest
<br/>
<i>cb</i> callback function that is called for each attribute in the nest
<br/>
<i>data</i> pointer to data passed to the callback function</p>
<p>This function allows you to iterate over the sequence of attributes that compose the Netlink message. You can then put the attribute in an array as it usually happens at this stage or you can use any other data structure (such as lists or trees).</p>

<p>This function propagates the return value of the callback, which can be MNL_CB_ERROR, MNL_CB_OK or MNL_CB_STOP.</p>
<p>Definition at line <b>282</b> of file <b>attr.c</b>.</p> <h3>int mnl_attr_parse_payload (const void * payload, size_t payload_len, mnl_attr_cb_t cb, void * data)</h3>
<p>mnl_attr_parse_payload - parse attributes in payload of Netlink message</p>
<p><b>Parameters</b></p>
<p><i>payload</i> pointer to payload of the Netlink message
<br/>
<i>payload_len</i> payload length that contains the attributes
<br/>
<i>cb</i> callback function that is called for each attribute
<br/>
<i>data</i> pointer to data that is passed to the callback function</p>
<p>This function takes a pointer to the area that contains the attributes, commonly known as the payload of the Netlink message. Thus, you have to pass a pointer to the Netlink message payload, instead of the entire message.</p>

<p>This function allows you to iterate over the sequence of attributes that are located at some payload offset. You can then put the attributes in one array as usual, or you can use any other data structure (such as lists or trees).</p>

<p>This function propagates the return value of the callback, which can be MNL_CB_ERROR, MNL_CB_OK or MNL_CB_STOP.</p>
<p>Definition at line <b>313</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put (struct nlmsghdr * nlh, uint16_t type, size_t len, const void * data)</h3>
<p>mnl_attr_put - add an attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type that you want to add
<br/>
<i>len</i> netlink attribute payload length
<br/>
<i>data</i> pointer to the data that will be stored by the new attribute</p>
<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>395</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, size_t len, const void * data)</h3>
<p>mnl_attr_put_check - add an attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type that you want to add
<br/>
<i>len</i> netlink attribute payload length
<br/>
<i>data</i> pointer to the data that will be stored by the new attribute</p>
<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned.</p>
<p>Definition at line <b>540</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put_str (struct nlmsghdr * nlh, uint16_t type, const char * data)</h3>
<p>mnl_attr_put_str - add string attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> pointer to string data that is stored by the new attribute</p>
<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>481</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_str_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, const char * data)</h3>
<p>mnl_attr_put_str_check - add string attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> pointer to string data that is stored by the new attribute</p>
<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned. This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>647</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put_strz (struct nlmsghdr * nlh, uint16_t type, const char * data)</h3>
<p>mnl_attr_put_strz - add string attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> pointer to string data that is stored by the new attribute</p>
<p>This function is similar to mnl_attr_put_str, but it includes the NUL/zero ('\0') terminator at the end of the string.</p>

<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>499</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_strz_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, const char * data)</h3>
<p>mnl_attr_put_strz_check - add string attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> pointer to string data that is stored by the new attribute</p>
<p>This function is similar to mnl_attr_put_str, but it includes the NUL/zero ('\0') terminator at the end of the string.</p>

<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned.</p>
<p>Definition at line <b>669</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put_u16 (struct nlmsghdr * nlh, uint16_t type, uint16_t data)</h3>
<p>mnl_attr_put_u16 - add 16-bit unsigned integer attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 16-bit unsigned integer data that is stored by the new attribute</p>
<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>436</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_u16_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, uint16_t data)</h3>
<p>mnl_attr_put_u16_check - add 16-bit unsigned int attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 16-bit unsigned integer data that is stored by the new attribute</p>
<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned. This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>584</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put_u32 (struct nlmsghdr * nlh, uint16_t type, uint32_t data)</h3>
<p>mnl_attr_put_u32 - add 32-bit unsigned integer attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 32-bit unsigned integer data that is stored by the new attribute</p>
<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>451</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_u32_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, uint32_t data)</h3>
<p>mnl_attr_put_u32_check - add 32-bit unsigned int attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 32-bit unsigned integer data that is stored by the new attribute</p>
<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned. This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>605</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put_u64 (struct nlmsghdr * nlh, uint16_t type, uint64_t data)</h3>
<p>mnl_attr_put_u64 - add 64-bit unsigned integer attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 64-bit unsigned integer data that is stored by the new attribute</p>
<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>466</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_u64_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, uint64_t data)</h3>
<p>mnl_attr_put_u64_check - add 64-bit unsigned int attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 64-bit unsigned integer data that is stored by the new attribute</p>
<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned. This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>626</b> of file <b>attr.c</b>.</p> <h3>void mnl_attr_put_u8 (struct nlmsghdr * nlh, uint16_t type, uint8_t data)</h3>
<p>mnl_attr_put_u8 - add 8-bit unsigned integer attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 8-bit unsigned integer data that is stored by the new attribute</p>
<p>This function updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute.</p>
<p>Definition at line <b>421</b> of file <b>attr.c</b>.</p> <h3>bool mnl_attr_put_u8_check (struct nlmsghdr * nlh, size_t buflen, uint16_t type, uint8_t data)</h3>
<p>mnl_attr_put_u8_check - add 8-bit unsigned int attribute to netlink message</p>
<p><b>Parameters</b></p>
<p><i>nlh</i> pointer to the netlink message
<br/>
<i>buflen</i> size of buffer which stores the message
<br/>
<i>type</i> netlink attribute type
<br/>
<i>data</i> 8-bit unsigned integer data that is stored by the new attribute</p>
<p>This function first checks that the data can be added to the message (fits into the buffer) and then updates the length field of the Netlink message (nlmsg_len) by adding the size (header + payload) of the new attribute. The function returns true if the attribute could be added to the message, otherwise false is returned.</p>
<p>Definition at line <b>563</b> of file <b>attr.c</b>.</p> <h3>int mnl_attr_type_valid (const struct nlattr * attr, uint16_t max)</h3>
<p>mnl_attr_type_valid - check if the attribute type is valid</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to attribute to be checked
<br/>
<i>max</i> maximum attribute type</p>
<p>This function allows one to check if the attribute type is higher than the maximum supported type. If the attribute type is invalid, this function returns -1 and errno is explicitly set. On success, this function returns 1.</p>

<p>Strict attribute checking in user-space is not a good idea since you may run an old application with a newer kernel that supports new attributes. This leads to backward compatibility breakages in user-space. Better check if you support an attribute, if not, skip it.</p>
<p>Definition at line <b>127</b> of file <b>attr.c</b>.</p> <h3>int mnl_attr_validate (const struct nlattr * attr, enum mnl_attr_data_type type)</h3>
<p>mnl_attr_validate - validate netlink attribute (simplified version)</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute that we want to validate
<br/>
<i>type</i> data type (see enum mnl_attr_data_type)</p>
<p>The validation is based on the data type. Specifically, it checks that integers (u8, u16, u32 and u64) have enough room for them. This function returns -1 in case of error, and errno is explicitly set.</p>
<p>Definition at line <b>207</b> of file <b>attr.c</b>.</p> <h3>int mnl_attr_validate2 (const struct nlattr * attr, enum mnl_attr_data_type type, size_t exp_len)</h3>
<p>mnl_attr_validate2 - validate netlink attribute (extended version)</p>
<p><b>Parameters</b></p>
<p><i>attr</i> pointer to netlink attribute that we want to validate
<br/>
<i>type</i> attribute type (see enum mnl_attr_data_type)
<br/>
<i>exp_len</i> expected attribute data size</p>
<p>This function allows one to perform a more accurate validation for attributes whose size is variable. If the size of the attribute is not what is expected, this functions returns -1 and errno is explicitly set.</p>
<p>Definition at line <b>229</b> of file <b>attr.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libmnl from the source code.</p>
