---
title: "pmUnpackHighResEventRecords(3)"
name: "pmunpackhighreseventrecords"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmunpackhighreseventrecords/"
description: "pmUnpackHighResEventRecords, pmUnpackEventRecords – unpack event records"
---

<p><b>pmUnpackHighResEventRecords</b>, <b>pmUnpackEventRecords</b> - unpack event records</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmUnpackHighResEventRecords(pmValueSet *<i>vsp</i>, <br/> int <i>idx</i>, pmResult ***<i>hrap</i>); <br/> <br/> int pmUnpackEventRecords(pmValueSet *<i>vsp</i>, <br/> int <i>idx</i>, pmResult_v2 ***<i>rap</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Event records are encoded as a packed array of records within a <i>pmResult</i> using a container metric with a value of type <b>PM_TYPE_HIGHRES_EVENT</b> and a <i>pmResult_v2</i> when using a metric with a value of type <b>PM_TYPE_EVENT</b>.</p>
<p><b>pmUnpackHighResEventRecords</b> and <b>pmUnpackEventRecords</b> may be used to unpack event records from a metric value identified by <i>vsp</i> and <i>idx</i>. If the metric has a singular value, <i>idx</i> should be 0, else the ordinal instance value identified by <i>idx</i> will be unpacked, i.e. vsp-&gt;vlist[idx]. The unpacked records are turned into either <i>pmResult</i> or <i>pmResult_v2</i> structures, one per event record and one metric per event parameter, and <i>hrap</i> or <i>rap</i> is returned as a pointer to an array (NULL pointer terminated) of pointers to the result structures.</p>
<p>The only difference between the two result types is the timestamp scale; the <i>pmResult</i> allows for nanosecond precision, whereas <i>pmResult_v2</i> allows for microsecond resolution.</p>
<p>Some control information from the packed event records is unpacked into additional ``anonymous'' metrics as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>If the event record has a non-zero flags value, then the corresponding <i>pmResult</i>/<i>pmResult_v2</i> will have the flags value encoded with the additional metric <b>event.flags</b> that is inserted ahead of all other event parameters.</dd> 
<dt>2.</dt> 
<dd>If the event record flag is set to <b>PM_EVENT_FLAG_MISSED</b>, then the corresponding <i>pmResult</i>/<i>pmResult_v2</i> will have one metric <b>event.missed</b> with a value that equals the number of event records ``missed'' because either the PMDA could not keep up, or the PMAPI client did not collect the event records fast enough.</dd>
</dl>
<p><b>pmUnpackHighResEventRecords</b> returns the number of <i>pmResult</i> structures as the return value, which is &gt;= 0 for success. Similarly, <b>pmUnpackEventRecords</b> returns the number of <i>pmResult_v2</i> structures as the return value, which is &gt;= 0 for success.</p>
<p><i>hrap</i> and the associated <i>pmResult</i> structures may be freed using the convenience function <b>pmFreeHighResEventResult</b>(3).</p>
<p>Similarly, <i>rap</i> and the associated <i>pmResult_v2</i> structures may be freed using the convenience function <b><a href="/docs/linux/man/3-pmfreeeventresult/">pmFreeEventResult</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The following errors are possible:</p>
<dl> 
<dt>PM_ERR_CONV</dt> 
<dd>The values associated with <i>vsp</i> are not encoded using the format PM_VAL_DPTR or PM_VAL_SPTR, or the flags at the head of the event record has an unexpected value.</dd> 
<dt>PM_ERR_INST</dt> 
<dd>The value associated with <i>vsp</i> is not singular as expected.</dd> 
<dt>PM_ERR_TYPE</dt> 
<dd><i>vsp</i> is not a value of type <b>PM_TYPE_HIGHRES_EVENT</b> for <b>pmUnpackHighResEventRecords</b> or <b>PM_TYPE_EVENT</b> for <b>pmUnpackEventRecords</b>.</dd> 
<dt>PM_ERR_TOOSMALL</dt> 
<dd>The value identified by <i>vsp</i> is not legal because the value length is less than the minimum size, or the number of event records encoded in the (value header) <i>pmHighResEventArray</i>/<i>pmEventArray</i> structure is negative, or the number of missed event records in the array is negative.</dd> 
<dt>PM_ERR_TOOBIG</dt> 
<dd>Either <b>vsp</b> indicates more than one value is present (all the event records are expected to be packed in a single metric value), or when unpacking the event records, the processing continues past the end of the enclosing value. Indicates corruption of the packed event record.</dd> 
<dt>PM_ERR_TYPE</dt> 
<dd>Event parameters must have one of the arithmetic types, else <b>PM_TYPE_AGGREGATE</b>, <b>PM_TYPE_STRING</b> or <b>PM_TYPE_AGGREGATE_STATIC</b>.</dd> 
<dt>other values &lt; 0</dt> 
<dd>refer to <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmfreeeventresult/">pmFreeEventResult</a></b>(3).</p>
