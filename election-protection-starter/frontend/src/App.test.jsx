import { render, screen } from '@testing-library/react';
import App from './App';

describe('App', () => {
  it('renders the chat interface', () => {
    render(<App />);

    // Check for the input field
    const inputElement = screen.getByPlaceholderText(/Type your message.../i);
    expect(inputElement).toBeInTheDocument();

    // Check for the send button
    const sendButton = screen.getByRole('button', { name: /Send/i });
    expect(sendButton).toBeInTheDocument();
  });
});
