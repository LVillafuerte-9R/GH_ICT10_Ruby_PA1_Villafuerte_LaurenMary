from pyscript import display

Art_Club = {'𝓐𝓶𝓪𝓷𝓭𝓪 𝓨𝓪𝓸', '𝓢𝓱𝓪𝓵𝓪𝓷𝓲𝓮 𝓖𝓪𝓻𝓪𝓫𝓲𝓵𝓮𝓼', '𝓥𝓪𝓭𝓪 𝓐𝓰𝓮𝓷𝓪'}
COCC = {'𝘼𝙞𝙨𝙝𝙖 𝙇𝙚𝙙𝙚𝙨𝙢𝙖', '𝙆𝙤𝙗𝙮 𝘽𝙖𝙮𝙡𝙤𝙣', '𝙈𝙖𝙧𝙮𝙖𝙢 𝙇𝙚𝙙𝙚𝙨𝙢𝙖'}

display('𝒜𝓇𝓉 𝒞𝓁𝓊𝒷 𝑀𝑒𝓂𝒷𝑒𝓇𝓈:', target='output')
display(𝒜𝓇𝓉_𝒞𝓁𝓊𝒷, target='output')
display('𝗖𝗢𝗖𝗖 𝗠𝗲𝗺𝗯𝗲𝗿𝘀:', target='output')
display(𝗖𝗢𝗖𝗖, target='output')

display('(At least one club):', target='output')
display(Art_Club | COCC, target="output")

display('(Both clubs):', target='output')
display(Art_Club & COCC, target='output')

display('Only in Art Club:', target='output')
display(Art_Club - COCC, target='output')

display('Only in COCC:', target='output')
display(COCC - Art_Club, target='output')

display('Exactly One Club:', target='output')
display(Art_Club ^ COCC, target='output')