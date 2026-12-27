import streamlit as st


st.set_page_config(
	page_title="Six Months With You",
	page_icon="💌",
	layout="centered",
)

st.markdown(
	"""
	<style>
	.stApp {
		background: linear-gradient(160deg, #fff8f5 0%, #f9e8e7 52%, #f4e3ec 100%);
		color: #382932;
	}
	.block-container { max-width: 760px; padding-top: 3rem; padding-bottom: 3rem; }
	.hero {
		text-align: center;
		padding: 2rem 1.5rem;
		border: 1px solid rgba(126, 67, 91, .16);
		border-radius: 28px;
		background: rgba(255, 255, 255, .72);
		box-shadow: 0 14px 40px rgba(104, 57, 78, .08);
	}
	.eyebrow { color: #a45b78; letter-spacing: .16em; text-transform: uppercase; font-size: .75rem; }
	.hero h1 { color: #5b3549; font-size: clamp(2.2rem, 7vw, 3.5rem); margin: .4rem 0; }
	.hero p { color: #765d6a; font-size: 1.08rem; margin-bottom: 0; }
	.section-title { color: #5b3549; margin: 2rem 0 1rem; }
	.moment {
		background: rgba(255, 255, 255, .82);
		border: 1px solid rgba(126, 67, 91, .13);
		border-radius: 18px;
		padding: 1rem 1.2rem;
		margin: .65rem 0;
	}
	.time { color: #a45b78; font-weight: 700; font-size: .9rem; }
	.moment h3 { color: #513347; margin: .2rem 0; font-size: 1.15rem; }
	.moment p { color: #765d6a; margin: 0; }
	.note {
		text-align: center; color: #765d6a; padding: 1.2rem;
		border-radius: 18px; background: rgba(255,255,255,.55); margin-top: 1.5rem;
	}
	</style>
	""",
	unsafe_allow_html=True,
)

st.markdown(
	"""
	<div class="hero">
	  <div class="eyebrow">A little date, boopfinity of love</div>
	  <h1>Six months with wubby pup 💕</h1>
	  <p>Here’s to our favorite kind of evening: just us.</p>
	</div>
	""",
	unsafe_allow_html=True,
)

st.markdown('<h2 class="section-title">Our evening together ✨</h2>', unsafe_allow_html=True)

moments = [
	("5:00 PM", "I’ll pick you up", "Your evening officially begins—dress code is black 🖤"),
	("6:00 PM", "Dinner at Colletta’s", "Italian dinner and a lovely night out 🍝"),
	("After dinner", "Jeni’s for dessert", "Brambleberry Crisp + Gooey Butter Cake. Our favorite 🍦"),
	("Then", "Back to my house", "The sweetest part is getting to spend the evening together and our cuddles 🏡"),
]

for time, title, description in moments:
	st.markdown(
		f'<div class="moment"><div class="time">{time}</div>'
		f'<h3>{title}</h3><p>{description}</p></div>',
		unsafe_allow_html=True,
	)

st.markdown(
	'<div class="note">Happy six months, doo doo. I’m really glad it’s you. 💌</div>',
	unsafe_allow_html=True,
)
