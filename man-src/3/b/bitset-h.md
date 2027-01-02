---
title: "Bitset.h(3)"
name: "bitset-h"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bitset-h/"
description: "include/Zycore/Bitset.h"
---

<p>include/Zycore/Bitset.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Allocator.h&gt;
#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/Types.h&gt;
#include &lt;Zycore/Vector.h&gt;</code></pre><h3>Classes</h3><p>struct ZyanBitset_</p><h3>Typedefs</h3><pre><code>typedef struct ZyanBitset_ ZyanBitset
typedef ZyanStatus(* ZyanBitsetByteOperation) (ZyanU8 *v1, const ZyanU8 *v2)</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanStatus ZyanBitsetInit (ZyanBitset *bitset, ZyanUSize count)
ZYCORE_EXPORT ZyanStatus ZyanBitsetInitEx (ZyanBitset *bitset, ZyanUSize count, ZyanAllocator *allocator, ZyanU8 growth_factor, ZyanU8 shrink_threshold)
ZYCORE_EXPORT ZyanStatus ZyanBitsetInitBuffer (ZyanBitset *bitset, ZyanUSize count, void *buffer, ZyanUSize capacity)
ZYCORE_EXPORT ZyanStatus ZyanBitsetDestroy (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetPerformByteOperation (ZyanBitset *destination, const ZyanBitset *source, ZyanBitsetByteOperation operation)
ZYCORE_EXPORT ZyanStatus ZyanBitsetAND (ZyanBitset *destination, const ZyanBitset *source)
ZYCORE_EXPORT ZyanStatus ZyanBitsetOR (ZyanBitset *destination, const ZyanBitset *source)
ZYCORE_EXPORT ZyanStatus ZyanBitsetXOR (ZyanBitset *destination, const ZyanBitset *source)
ZYCORE_EXPORT ZyanStatus ZyanBitsetFlip (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetSet (ZyanBitset *bitset, ZyanUSize index)
ZYCORE_EXPORT ZyanStatus ZyanBitsetReset (ZyanBitset *bitset, ZyanUSize index)
ZYCORE_EXPORT ZyanStatus ZyanBitsetAssign (ZyanBitset *bitset, ZyanUSize index, ZyanBool value)
ZYCORE_EXPORT ZyanStatus ZyanBitsetToggle (ZyanBitset *bitset, ZyanUSize index)
ZYCORE_EXPORT ZyanStatus ZyanBitsetTest (ZyanBitset *bitset, ZyanUSize index)
ZYCORE_EXPORT ZyanStatus ZyanBitsetTestMSB (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetTestLSB (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetSetAll (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetResetAll (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetPush (ZyanBitset *bitset, ZyanBool value)
ZYCORE_EXPORT ZyanStatus ZyanBitsetPop (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetClear (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetReserve (ZyanBitset *bitset, ZyanUSize count)
ZYCORE_EXPORT ZyanStatus ZyanBitsetShrinkToFit (ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetGetSize (const ZyanBitset *bitset, ZyanUSize *size)
ZYCORE_EXPORT ZyanStatus ZyanBitsetGetCapacity (const ZyanBitset *bitset, ZyanUSize *capacity)
ZYCORE_EXPORT ZyanStatus ZyanBitsetGetSizeBytes (const ZyanBitset *bitset, ZyanUSize *size)
ZYCORE_EXPORT ZyanStatus ZyanBitsetGetCapacityBytes (const ZyanBitset *bitset, ZyanUSize *capacity)
ZYCORE_EXPORT ZyanStatus ZyanBitsetCount (const ZyanBitset *bitset, ZyanUSize *count)
ZYCORE_EXPORT ZyanStatus ZyanBitsetAll (const ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetAny (const ZyanBitset *bitset)
ZYCORE_EXPORT ZyanStatus ZyanBitsetNone (const ZyanBitset *bitset)</code></pre><h2>Detailed Description</h2>
<p>Implements the bitset class.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>ZyanBitset_</b> <b>ZyanBitset</b></h3>
<p>Defines the <b>ZyanVector</b><b> struct.</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h3>typedef <b>ZyanStatus</b>(* ZyanBitsetByteOperation) (ZyanU8 *v1, const ZyanU8 *v2)</h3>
<p>Defines the <b>ZyanBitsetByteOperation</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>v1</i> A pointer to the first byte. This value receives the result after performing the desired operation.
<br/>
<i>v2</i> A pointer to the second byte.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This function is used to perform byte-wise operations on two <b>ZyanBitset</b><b> instances.</b></p> <h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetAll (const <b>ZyanBitset</b> * bitset)</h3>
<p>Checks, if all bits of the given bitset are set.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b>, if all bits are set, </b><b>ZYAN_STATUS_FALSE</b><b>, if not. Another zyan status code, if an error occurred.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetAND (<b>ZyanBitset</b> * destination, const <b>ZyanBitset</b> * source)</h3>
<p>Performs a logical AND operation on the given <b>ZyanBitset</b><b> instances.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the first input and as the destination.</b>
<br/>
<i>source</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the second input.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>If the destination bitmask contains more bits than the source one, the state of the remaining bits will be undefined.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetAny (const <b>ZyanBitset</b> * bitset)</h3>
<p>Checks, if at least one bit of the given bitset is set.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b>, if at least one bit is set, </b><b>ZYAN_STATUS_FALSE</b><b>, if not. Another zyan status code, if an error occurred.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetAssign (<b>ZyanBitset</b> * bitset, ZyanUSize index, <b>ZyanBool</b> value)</h3>
<p>Sets the bit at index of the given <b>ZyanBitset</b><b> instance to the specified </b>value<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>index</i> The bit index.
<br/>
<i>value</i> The new value.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetClear (<b>ZyanBitset</b> * bitset)</h3>
<p>Deletes all bits of the given <b>ZyanBitset</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetCount (const <b>ZyanBitset</b> * bitset, ZyanUSize * count)</h3>
<p>Returns the amount of bits set in the given bitset.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>count</i> Receives the amount of bits set in the given bitset.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetDestroy (<b>ZyanBitset</b> * bitset)</h3>
<p>Destroys the given <b>ZyanBitset</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetFlip (<b>ZyanBitset</b> * bitset)</h3>
<p>Flips all bits of the given <b>ZyanBitset</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetGetCapacity (const <b>ZyanBitset</b> * bitset, ZyanUSize * capacity)</h3>
<p>Returns the current capacity of the bitset in bits.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>capacity</i> Receives the size of the bitset in bits.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetGetCapacityBytes (const <b>ZyanBitset</b> * bitset, ZyanUSize * capacity)</h3>
<p>Returns the current capacity of the bitset in bytes.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>capacity</i> Receives the size of the bitset in bytes.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetGetSize (const <b>ZyanBitset</b> * bitset, ZyanUSize * size)</h3>
<p>Returns the current size of the bitset in bits.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>size</i> Receives the size of the bitset in bits.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetGetSizeBytes (const <b>ZyanBitset</b> * bitset, ZyanUSize * size)</h3>
<p>Returns the current size of the bitset in bytes.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>size</i> Receives the size of the bitset in bytes.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanStatus</b> ZyanBitsetInit (<b>ZyanBitset</b> * bitset, ZyanUSize count)</h3>
<p>Initializes the given <b>ZyanBitset</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>count</i> The initial amount of bits.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The space for the bitset is dynamically allocated by the default allocator using the default growth factor and the default shrink threshold.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetInitBuffer (<b>ZyanBitset</b> * bitset, ZyanUSize count, void * buffer, ZyanUSize capacity)</h3>
<p>Initializes the given <b>ZyanBitset</b><b> instance and configures it to use a custom user defined buffer with a fixed size.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>count</i> The initial amount of bits.
<br/>
<i>buffer</i> A pointer to the buffer that is used as storage for the bits.
<br/>
<i>capacity</i> The maximum capacity (number of bytes) of the buffer.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetInitEx (<b>ZyanBitset</b> * bitset, ZyanUSize count, <b>ZyanAllocator</b> * allocator, ZyanU8 growth_factor, ZyanU8 shrink_threshold)</h3>
<p>Initializes the given <b>ZyanBitset</b><b> instance and sets a custom </b>allocator<b> and memory allocation/deallocation parameters.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>count</i> The initial amount of bits.
<br/>
<i>allocator</i> A pointer to a <b>ZyanAllocator</b><b> instance.</b>
<br/>
<i>growth_factor</i> The growth factor.
<br/>
<i>shrink_threshold</i> The shrink threshold.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>A growth factor of 1 disables overallocation and a shrink threshold of 0 disables dynamic shrinking.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetNone (const <b>ZyanBitset</b> * bitset)</h3>
<p>Checks, if none bits of the given bitset are set.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b>, if none bits are set, </b><b>ZYAN_STATUS_FALSE</b><b>, if not. Another zyan status code, if an error occurred.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetOR (<b>ZyanBitset</b> * destination, const <b>ZyanBitset</b> * source)</h3>
<p>Performs a logical OR operation on the given <b>ZyanBitset</b><b> instances.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the first input and as the destination.</b>
<br/>
<i>source</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the second input.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>If the destination bitmask contains more bits than the source one, the state of the remaining bits will be undefined.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetPerformByteOperation (<b>ZyanBitset</b> * destination, const <b>ZyanBitset</b> * source, <b>ZyanBitsetByteOperation</b> operation)</h3>
<p>Performs a byte-wise operation for every byte in the given <b>ZyanBitset</b><b> instances.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the first input and as the destination.</b>
<br/>
<i>source</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the second input.</b>
<br/>
<i>operation</i> A pointer to the function that performs the desired operation.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>The operation callback is invoked once for every byte in the smallest of the <b>ZyanBitset</b><b> instances.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetPop (<b>ZyanBitset</b> * bitset)</h3>
<p>Removes the last bit of the bitset.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetPush (<b>ZyanBitset</b> * bitset, <b>ZyanBool</b> value)</h3>
<p>Adds a new bit at the end of the bitset.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>value</i> The value of the new bit.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetReserve (<b>ZyanBitset</b> * bitset, ZyanUSize count)</h3>
<p>Changes the capacity of the given <b>ZyanBitset</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>count</i> The new capacity (number of bits).</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetReset (<b>ZyanBitset</b> * bitset, ZyanUSize index)</h3>
<p>Sets the bit at index of the given <b>ZyanBitset</b><b> instance to </b>0<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>index</i> The bit index.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetResetAll (<b>ZyanBitset</b> * bitset)</h3>
<p>Sets all bits of the given <b>ZyanBitset</b><b> instance to </b>0<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetSet (<b>ZyanBitset</b> * bitset, ZyanUSize index)</h3>
<p>Sets the bit at index of the given <b>ZyanBitset</b><b> instance to </b>1<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>index</i> The bit index.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetSetAll (<b>ZyanBitset</b> * bitset)</h3>
<p>Sets all bits of the given <b>ZyanBitset</b><b> instance to </b>1<b>.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetShrinkToFit (<b>ZyanBitset</b> * bitset)</h3>
<p>Shrinks the capacity of the given bitset to match it's size.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetTest (<b>ZyanBitset</b> * bitset, ZyanUSize index)</h3>
<p>Returns the value of the bit at index.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>index</i> The bit index.</p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b>, if the bit is set or </b><b>ZYAN_STATUS_FALSE</b><b>, if not, Another zyan status code, if an error occurred.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetTestLSB (<b>ZyanBitset</b> * bitset)</h3>
<p>Returns the value of the least significant bit.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b>, if the bit is set or </b><b>ZYAN_STATUS_FALSE</b><b>, if not. Another zyan status code, if an error occurred.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetTestMSB (<b>ZyanBitset</b> * bitset)</h3>
<p>Returns the value of the most significant bit.</p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b></p>
<p><b>Returns</b></p>
<p><b>ZYAN_STATUS_TRUE</b><b>, if the bit is set or </b><b>ZYAN_STATUS_FALSE</b><b>, if not. Another zyan status code, if an error occurred.</b></p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetToggle (<b>ZyanBitset</b> * bitset, ZyanUSize index)</h3>
<p>Toggles the bit at index of the given <b>ZyanBitset</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>bitset</i> A pointer to the <b>ZyanBitset</b><b> instance.</b>
<br/>
<i>index</i> The bit index.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanBitsetXOR (<b>ZyanBitset</b> * destination, const <b>ZyanBitset</b> * source)</h3>
<p>Performs a logical XOR operation on the given <b>ZyanBitset</b><b> instances.</b></p>

<p><b>Parameters</b></p>
<p><i>destination</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the first input and as the destination.</b>
<br/>
<i>source</i> A pointer to the <b>ZyanBitset</b><b> instance that is used as the second input.</b></p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>If the destination bitmask contains more bits than the source one, the state of the remaining bits will be undefined.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
